package com.zeeflow.shell

import java.math.BigDecimal
import java.text.NumberFormat
import java.time.LocalDate
import java.util.Locale

internal data class Money(val minorUnits: Long, val currency: String = "EGP", val exponent: Int = 2) {
    fun number(locale: Locale, wholeIfExact: Boolean = false): String {
        val exact = BigDecimal.valueOf(minorUnits, exponent)
        val decimals = if (wholeIfExact && exact.stripTrailingZeros().scale() <= 0) 0 else exponent
        return NumberFormat.getNumberInstance(locale).apply {
            minimumFractionDigits = decimals
            maximumFractionDigits = decimals
        }.format(exact)
    }
}

internal enum class EntryKind { Opening, Expense }
internal enum class MetricGap { EligibleNights, HistoryOrBasis }

internal data class ActivityRow(
    val id: String,
    val kind: EntryKind,
    val date: LocalDate,
    val delta: Money,
)

internal data class ScheduledSample(val id: String, val date: LocalDate, val amount: Money)

internal data class PaymentPreview(
    val scheduled: List<ScheduledSample> = emptyList(),
    val referenceTotal: Money? = null,
    val priorReferenceAmount: Money? = null,
    val bookingObligation: Money? = null,
)

internal data class HomePreview(val accountBalance: Money?, val recentActivity: List<ActivityRow>?)

internal data class InsightsPreview(val accountBalance: Money? = null, val gaps: Set<MetricGap> = emptySet())

internal interface ShellReadPort {
    val asOf: LocalDate
    fun home(space: Space): HomePreview
    fun activity(space: Space): List<ActivityRow>?
    fun payments(space: Space): PaymentPreview
    fun insights(space: Space): InsightsPreview
}

internal class FixtureReadPort(
    override val asOf: LocalDate,
    private val personalBalance: Money,
    private val personalActivity: List<ActivityRow>,
    private val rentalObligation: Money,
    private val rentalMetricGaps: Set<MetricGap>,
) : ShellReadPort {
    // S06 is a presentation specimen, separate from the PLAN-003 account snapshot.
    // Preserve its amounts verbatim; these rows do not evidence coverage or settlement.
    private val personalPaymentSpecimen = PaymentPreview(
        scheduled = listOf(
            ScheduledSample("fx.s06.internet", LocalDate.of(2026, 12, 15), Money(85_000)),
            ScheduledSample("fx.s06.school", LocalDate.of(2026, 12, 20), Money(910_000)),
            ScheduledSample("fx.s06.car", LocalDate.of(2026, 12, 25), Money(850_000)),
        ),
        referenceTotal = Money(1_845_000),
        priorReferenceAmount = Money(85_000),
    )

    override fun home(space: Space) = when (space) {
        Space.Personal -> HomePreview(personalBalance, personalActivity)
        Space.Rental -> HomePreview(null, null)
    }

    override fun activity(space: Space) = when (space) {
        Space.Personal -> personalActivity
        Space.Rental -> null
    }

    override fun payments(space: Space) = when (space) {
        Space.Personal -> personalPaymentSpecimen
        // The confirmed S11 snapshot has a booking obligation, not a due date or settlement.
        Space.Rental -> PaymentPreview(bookingObligation = rentalObligation)
    }

    override fun insights(space: Space) = when (space) {
        Space.Personal -> InsightsPreview(accountBalance = personalBalance)
        Space.Rental -> InsightsPreview(gaps = rentalMetricGaps)
    }
}
