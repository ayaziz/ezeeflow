package com.zeeflow.shell

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

class ManualExpenseAmountTest {
    @Test fun parsesEnglishAndArabicWithoutRounding() {
        assertEquals(1250L, parseExpenseAmount("12.50"))
        assertEquals(1250L, parseExpenseAmount("\u0661\u0662\u066b\u0665\u0660"))
        assertEquals(5L, parseExpenseAmount("0.05"))
    }

    @Test fun rejectsZeroNegativeAmbiguousAndOverPreciseAmounts() {
        for (input in listOf("", "0", "-1", "1,234", "1.001", "1e2", "99999999999999999.99")) {
            assertNull(input, parseExpenseAmount(input))
        }
    }
}
