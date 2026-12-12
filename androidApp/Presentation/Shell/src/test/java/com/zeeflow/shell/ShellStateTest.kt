package com.zeeflow.shell

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Test

class ShellStateTest {
    @Test
    fun scopeChoiceDoesNotChangeCurrentTabOrBackOrigin() {
        val payments = ShellState().open(Destination.Payments)
        val rentalPayments = payments.copy(spacesOpen = true).choose(Space.Rental)
        assertEquals(Destination.Payments, rentalPayments.destination)
        assertEquals(Space.Rental, rentalPayments.space)
        assertFalse(rentalPayments.spacesOpen)
        val returned = requireNotNull(rentalPayments.back())
        assertEquals(Destination.Home, returned.destination)
        assertEquals(Space.Rental, returned.space)
        assertNull(returned.back())
    }

    @Test
    fun backFromRestoredPickerReturnsToInvokingDestinationAndScope() {
        val activity = ShellState(Space.Rental).open(Destination.Activity)
        val before = activity.copy(spacesOpen = true)
        val restored = ShellState.restore(before.save())
        assertEquals(before, restored)
        assertEquals(activity, restored.back())
    }

    @Test
    fun repeatedNavigationDoesNotInsertDuplicateHistory() {
        val insights = ShellState().open(Destination.Insights)
        assertEquals(insights, insights.open(Destination.Insights))
        val backToInsights = insights.open(Destination.Activity).open(Destination.Insights)
        assertEquals(listOf(Destination.Home, Destination.Activity), backToInsights.history)
    }
}
