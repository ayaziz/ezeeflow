package com.zeeflow.shell

import java.time.LocalDate
import java.util.Locale
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

class FixtureReadPortTest {
    private val date = LocalDate.of(2026, 12, 10)
    private val port: ShellReadPort = FixtureReadPort(
        asOf = date,
        personalBalance = Money(8_750),
        personalActivity = listOf(
            ActivityRow("fx.journal.opening", EntryKind.Opening, date, Money(10_000)),
            ActivityRow("fx.journal.expense", EntryKind.Expense, date, Money(-1_250)),
        ),
        rentalObligation = Money(1_750_000),
        rentalMetricGaps = setOf(MetricGap.EligibleNights, MetricGap.HistoryOrBasis),
    )

    @Test
    fun accountAndActivityFactsStayInPersonal() {
        assertEquals(Money(8_750), port.home(Space.Personal).accountBalance)
        assertEquals(listOf(10_000L, -1_250L), port.activity(Space.Personal)?.map { it.delta.minorUnits })
        assertEquals(Money(8_750), port.insights(Space.Personal).accountBalance)
        assertNull(port.home(Space.Rental).accountBalance)
        assertNull(port.activity(Space.Rental))
        assertNull(port.insights(Space.Rental).accountBalance)
        assertEquals(setOf(MetricGap.EligibleNights, MetricGap.HistoryOrBasis), port.insights(Space.Rental).gaps)
    }

    @Test
    fun personalSchedulePreservesListedDesignAmountsAndDates() {
        val payments = port.payments(Space.Personal)
        assertEquals(listOf(15, 20, 25), payments.scheduled.map { it.date.dayOfMonth })
        assertEquals(listOf(85_000L, 910_000L, 850_000L), payments.scheduled.map { it.amount.minorUnits })
        assertEquals(Money(1_845_000), payments.referenceTotal)
        assertEquals(Money(85_000), payments.priorReferenceAmount)
        assertNull(payments.bookingObligation)
    }

    @Test
    fun rentalBookingObligationIsNotADatedScheduleOrOutstandingAmount() {
        val payments = port.payments(Space.Rental)
        assertTrue(payments.scheduled.isEmpty())
        assertNull(payments.referenceTotal)
        assertNull(payments.priorReferenceAmount)
        assertEquals(Money(1_750_000), payments.bookingObligation)
    }

    @Test
    fun amountFormattingKeepsSignAndCentsWithoutRounding() {
        assertEquals("87.50", Money(8_750).number(Locale.US))
        assertEquals("-12.50", Money(-1_250).number(Locale.US, wholeIfExact = true))
        assertEquals("18,450", Money(1_845_000).number(Locale.US, wholeIfExact = true))
        assertEquals("٨٧٫٥٠", Money(8_750).number(Locale.forLanguageTag("ar-EG")))
    }
}
