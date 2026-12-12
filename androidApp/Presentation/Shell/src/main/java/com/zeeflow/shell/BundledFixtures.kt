package com.zeeflow.shell

import java.time.LocalDate
import java.time.OffsetDateTime
import org.json.JSONArray
import org.json.JSONObject

/** Reads only named, immutable synthetic variants; never combines receipt/allocation variants. */
internal fun bundledFixtures(json: String): ShellReadPort {
    val root = JSONObject(json)
    check(root.getInt("schemaVersion") == 1 && root.getString("mode") == "synthetic_fixture")
    check(root.getString("currencyRegistryVersion") == "fx.egp.v1")
    val clock = root.getJSONObject("asOf")
    check(clock.getString("timeZone") == "Africa/Cairo")
    val asOf = OffsetDateTime.parse(clock.getString("localDateTime")).toLocalDate()
    val views = root.getJSONArray("views").objects().associateBy { it.getString("id") }

    fun body(id: String, space: Space, route: String, state: String = "ready"): JSONObject {
        val snapshot = views.getValue(id)
        val scope = snapshot.getJSONObject("scope")
        check(scope.getString("workspaceId") == "fx.workspace.demo" &&
            scope.getString("spaceId") == space.fixtureId &&
            snapshot.getString("route") == route && snapshot.getString("state") == state)
        return snapshot.getJSONObject("body")
    }

    val balance = body("fx.view.home.ready", Space.Personal, "S01")
        .getJSONArray("totals").objects().single { it.getString("kind") == "account_balance" }
        .getJSONObject("money").money()

    val activity = body("fx.view.activity.ready", Space.Personal, "X03")
        .getJSONArray("rows").objects().map { row ->
            ActivityRow(
                row.getString("id"),
                when (val kind = row.getString("kind")) {
                    "opening" -> EntryKind.Opening
                    "expense" -> EntryKind.Expense
                    else -> error("Unsupported synthetic row kind: $kind")
                },
                LocalDate.parse(row.getString("localDate")),
                row.getJSONObject("accountDelta").money(),
            )
        }

    val obligation = body("fx.view.reservations.confirmed", Space.Rental, "S11")
        .getJSONObject("obligation").getJSONObject("amount").money()

    val gaps = body("fx.view.portfolio.unavailable", Space.Rental, "S08", "unavailable")
        .getJSONArray("metrics").objects().map { metric ->
            when (val reason = metric.getString("reason")) {
                "missing_eligible_night_denominator" -> MetricGap.EligibleNights
                "missing_noi_history_or_basis" -> MetricGap.HistoryOrBasis
                else -> error("Unsupported synthetic metric reason: $reason")
            }
        }.toSet()

    return FixtureReadPort(asOf, balance, activity, obligation, gaps)
}

private fun JSONArray.objects() = List(length()) { getJSONObject(it) }

private fun JSONObject.money(): Money {
    val currency = getString("currency")
    val exponent = getInt("exponent")
    check(currency == "EGP" && exponent == 2)
    return Money(getString("minorUnits").toLong(), currency, exponent)
}
