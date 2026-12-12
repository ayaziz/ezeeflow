package com.zeeflow.shell

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalFocusManager
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.text.style.TextDirection
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Dialog
import java.math.BigDecimal
import java.util.Locale

@Composable
internal fun ManualEntrySheet(
    scope: String,
    locale: Locale,
    onClose: () -> Unit,
    onDiscard: () -> Unit,
) {
    var amount by rememberSaveable { mutableStateOf("") }
    var showError by rememberSaveable { mutableStateOf(false) }
    var reviewing by rememberSaveable { mutableStateOf(false) }
    val focus = LocalFocusManager.current
    val minorUnits = parseExpenseAmount(amount)
    fun closeEditor() {
        showError = false
        onClose()
    }

    Dialog(onDismissRequest = { if (reviewing) reviewing = false else closeEditor() }) {
        Surface(
            modifier = Modifier.widthIn(max = 440.dp).imePadding(),
            shape = RoundedCornerShape(24.dp),
            color = ShellColors.Surface,
        ) {
            Column(
                Modifier.verticalScroll(rememberScrollState()).padding(20.dp),
                verticalArrangement = Arrangement.spacedBy(12.dp),
            ) {
                Text(
                    stringResource(if (reviewing) R.string.review_expense else R.string.manual_entry),
                    Modifier.semantics { heading() },
                    style = MaterialTheme.typography.headlineSmall,
                    color = ShellColors.Forest,
                )
                Text(scope, style = MaterialTheme.typography.labelLarge, color = ShellColors.Muted)
                if (reviewing) {
                    Text(
                        Money(checkNotNull(minorUnits)).display(locale),
                        style = MaterialTheme.typography.displaySmall,
                    )
                    Text(
                        stringResource(R.string.draft_not_recorded),
                        style = MaterialTheme.typography.bodyMedium,
                        color = ShellColors.Muted,
                    )
                } else {
                    OutlinedTextField(
                        value = amount,
                        onValueChange = { amount = it; showError = false },
                        modifier = Modifier.fillMaxWidth(),
                        label = { Text(stringResource(R.string.expense_amount)) },
                        supportingText = if (showError) {
                            { Text(stringResource(R.string.invalid_expense_amount)) }
                        } else null,
                        isError = showError,
                        singleLine = true,
                        textStyle = MaterialTheme.typography.bodyMedium.copy(textDirection = TextDirection.Ltr),
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal),
                    )
                }
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.End) {
                    TextButton(
                        onClick = if (reviewing) onDiscard else ::closeEditor,
                        modifier = Modifier.heightIn(min = 48.dp),
                    ) {
                        Text(stringResource(if (reviewing) R.string.close_draft else R.string.cancel))
                    }
                    Button(
                        onClick = {
                            if (reviewing) reviewing = false
                            else if (minorUnits == null) showError = true
                            else {
                                focus.clearFocus()
                                reviewing = true
                            }
                        },
                        modifier = Modifier.heightIn(min = 48.dp),
                    ) {
                        Text(stringResource(if (reviewing) R.string.edit_amount else R.string.review_expense))
                    }
                }
            }
        }
    }
}

private val expensePattern = Regex("[0-9]{1,17}(\\.[0-9]{1,2})?")

internal fun parseExpenseAmount(value: String): Long? {
    val normalized = value.trim().map { ch ->
        when (ch) {
            in '\u0660'..'\u0669' -> '0' + (ch - '\u0660')
            '\u066b' -> '.'
            else -> ch
        }
    }.joinToString("")
    if (!expensePattern.matches(normalized)) return null
    return try {
        BigDecimal(normalized).movePointRight(2).longValueExact().takeIf { it > 0 }
    } catch (_: ArithmeticException) {
        null
    }
}
