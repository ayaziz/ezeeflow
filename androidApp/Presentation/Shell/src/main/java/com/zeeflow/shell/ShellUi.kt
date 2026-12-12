package com.zeeflow.shell

import androidx.activity.compose.BackHandler
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.WindowInsetsSides
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.only
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.safeDrawing
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.sizeIn
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.selection.selectable
import androidx.compose.foundation.selection.selectableGroup
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.listSaver
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.saveable.rememberSaveableStateHolder
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.ui.focus.focusRequester
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.paneTitle
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import java.time.LocalDate
import java.time.format.DateTimeFormatter
import java.time.format.DecimalStyle
import java.time.format.FormatStyle
import java.time.format.TextStyle
import java.util.Locale

private val shellSaver = listSaver<ShellState, String>(
    save = { it.save() },
    restore = ShellState::restore,
)

@Composable
internal fun FinanceShell(port: ShellReadPort, logo: ImageBitmap, arabic: Boolean) {
    val locale = remember(arabic) { Locale.forLanguageTag(if (arabic) "ar-EG" else "en-EG") }
    var state by rememberSaveable(stateSaver = shellSaver) { mutableStateOf(ShellState()) }
    var returnToSwitch by remember { mutableStateOf(false) }
    val switchFocus = remember { FocusRequester() }
    val manualFocus = remember { FocusRequester() }
    var manualOpen by rememberSaveable { mutableStateOf(false) }
    val manualDrafts = rememberSaveableStateHolder()
    var returnToManual by remember { mutableStateOf(false) }
    val scroll = rememberSaveableStateHolder()
    val title = stringResource(if (state.spacesOpen) R.string.your_spaces else state.destination.label)
    val scope = stringResource(state.space.label)
    val pane = if (state.spacesOpen) title else stringResource(R.string.route_and_space, title, scope)

    fun back() {
        val next = state.back() ?: return
        returnToSwitch = state.spacesOpen
        state = next
    }

    BackHandler(enabled = state.spacesOpen || state.history.isNotEmpty(), onBack = ::back)
    LaunchedEffect(state.spacesOpen, returnToSwitch) {
        if (!state.spacesOpen && returnToSwitch) {
            switchFocus.requestFocus()
            returnToSwitch = false
        }
    }
    LaunchedEffect(manualOpen, returnToManual) {
        if (!manualOpen && returnToManual) {
            manualFocus.requestFocus()
            returnToManual = false
        }
    }

    Column(
        Modifier.fillMaxSize().background(ShellColors.Background).windowInsetsPadding(
            WindowInsets.safeDrawing.only(WindowInsetsSides.Top + WindowInsetsSides.Horizontal),
        ),
    ) {
        Box(Modifier.weight(1f).fillMaxWidth().semantics { paneTitle = pane }) {
            val key = if (state.spacesOpen) "spaces" else "${state.destination.name}:${state.space.name}"
            scroll.SaveableStateProvider(key) {
                Column(
                    Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(
                        start = 20.dp, end = 20.dp, top = 12.dp, bottom = 20.dp,
                    ),
                    verticalArrangement = Arrangement.spacedBy(12.dp),
                ) {
                    if (state.spacesOpen) {
                        SpacesHeader(title, ::back)
                        Disclosure()
                        Column(
                            Modifier.fillMaxWidth().selectableGroup(),
                            verticalArrangement = Arrangement.spacedBy(12.dp),
                        ) {
                            Space.entries.forEach { option ->
                                SpaceCard(option, state.space) {
                                    returnToSwitch = true
                                    state = state.choose(option)
                                }
                            }
                        }
                    } else {
                        ShellHeader(state.destination, scope, switchFocus, logo) {
                            state = state.copy(spacesOpen = true)
                        }
                        Disclosure()
                        when (state.destination) {
                            Destination.Home -> HomeContent(
                                port, state.space, locale, manualFocus,
                                onManual = { manualOpen = true },
                                open = { state = state.open(it) },
                            )
                            Destination.Activity -> ActivityContent(port, state.space, locale)
                            Destination.Payments -> PaymentsContent(port, state.space, locale)
                            Destination.Insights -> InsightsContent(port, state.space, locale)
                        }
                    }
                }
            }
        }
        ShellNavigation(state.destination) { state = state.open(it) }
    }
    if (manualOpen) {
        val draftKey = state.space.name
        fun closeManual() {
            returnToManual = true
            manualOpen = false
        }
        manualDrafts.SaveableStateProvider(draftKey) {
            ManualEntrySheet(
                scope = scope,
                locale = locale,
                onClose = ::closeManual,
                onDiscard = {
                    manualDrafts.removeState(draftKey)
                    closeManual()
                },
            )
        }
    }
}

@Composable
private fun ShellHeader(
    destination: Destination,
    scope: String,
    switchFocus: FocusRequester,
    logo: ImageBitmap,
    onSwitch: () -> Unit,
) {
    Row(
        Modifier.fillMaxWidth().heightIn(min = 48.dp),
        horizontalArrangement = Arrangement.spacedBy(8.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Box(Modifier.weight(1f)) {
            if (destination == Destination.Home) {
                Image(
                    bitmap = logo,
                    contentDescription = stringResource(R.string.app_name),
                    modifier = Modifier.widthIn(max = 140.dp).height(48.dp).semantics { heading() },
                    alignment = Alignment.CenterStart,
                )
            } else {
                Text(
                    stringResource(destination.label), Modifier.semantics { heading() },
                    style = MaterialTheme.typography.headlineSmall, color = ShellColors.Forest,
                )
            }
        }
        val switchLabel = stringResource(R.string.switch_space, scope)
        Row(
            Modifier.widthIn(max = 152.dp).heightIn(min = 48.dp)
                .clip(RoundedCornerShape(12.dp))
                .focusRequester(switchFocus)
                .clickable(role = Role.Button, onClick = onSwitch)
                .semantics { contentDescription = switchLabel }
                .padding(horizontal = 4.dp),
            horizontalArrangement = Arrangement.End,
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Text(
                text = scope,
                modifier = Modifier.clearAndSetSemantics {},
                style = MaterialTheme.typography.labelLarge,
                color = ShellColors.Muted,
            )
            Glyph(R.drawable.ic_expand, Modifier.size(18.dp), ShellColors.Muted)
        }
    }
}

@Composable
private fun SpacesHeader(title: String, onBack: () -> Unit) {
    Row(verticalAlignment = Alignment.CenterVertically) {
        Box(
            Modifier.size(48.dp).clip(RoundedCornerShape(12.dp))
                .clickable(role = Role.Button, onClick = onBack),
            contentAlignment = Alignment.Center,
        ) {
            Icon(painterResource(R.drawable.ic_back), stringResource(R.string.back))
        }
        Text(
            title, Modifier.semantics { heading() },
            style = MaterialTheme.typography.headlineSmall, color = ShellColors.Forest,
        )
    }
}

@Composable
private fun SpaceCard(option: Space, selected: Space, select: () -> Unit) {
    Row(
        Modifier.fillMaxWidth().clip(RoundedCornerShape(16.dp))
            .background(if (option == selected) ShellColors.Soft else ShellColors.Surface)
            .selectable(selected = option == selected, role = Role.RadioButton, onClick = select)
            .heightIn(min = 48.dp).padding(16.dp),
        horizontalArrangement = Arrangement.spacedBy(12.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        IconTile(if (option == Space.Personal) R.drawable.ic_person else R.drawable.ic_rental)
        Column(Modifier.weight(1f)) {
            Text(
                stringResource(if (option == Space.Personal) R.string.personal else R.string.rental_portfolio),
                style = MaterialTheme.typography.titleSmall, color = ShellColors.Forest,
            )
            if (option == Space.Personal) {
                Text(
                    stringResource(R.string.daily_finances),
                    style = MaterialTheme.typography.bodyMedium, color = ShellColors.Muted,
                )
            }
        }
        Glyph(R.drawable.ic_disclosure, Modifier.size(20.dp))
    }
}

@Composable
private fun ShellNavigation(active: Destination, onOpen: (Destination) -> Unit) {
    Column(
        Modifier.fillMaxWidth().background(ShellColors.Background)
            .windowInsetsPadding(WindowInsets.safeDrawing.only(WindowInsetsSides.Bottom)),
    ) {
        HorizontalDivider(color = ShellColors.Line)
        Row(Modifier.fillMaxWidth().heightIn(min = 56.dp).selectableGroup()) {
            Destination.entries.forEach { destination ->
                val selected = active == destination
                Column(
                    Modifier.weight(1f).heightIn(min = 56.dp)
                        .selectable(selected = selected, role = Role.Tab, onClick = { onOpen(destination) })
                        .padding(horizontal = 4.dp, vertical = 4.dp),
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.spacedBy(4.dp),
                ) {
                    Box(
                        Modifier.size(width = 40.dp, height = 26.dp).clip(RoundedCornerShape(12.dp))
                            .background(if (selected) ShellColors.Soft else ShellColors.Background),
                        contentAlignment = Alignment.Center,
                    ) {
                        Glyph(destination.icon, Modifier.size(22.dp),
                            if (selected) ShellColors.Forest else ShellColors.Muted)
                    }
                    Text(
                        stringResource(destination.label),
                        style = if (selected) MaterialTheme.typography.labelMedium
                            else MaterialTheme.typography.bodySmall,
                        color = if (selected) ShellColors.Forest else ShellColors.Muted,
                        textAlign = TextAlign.Center,
                    )
                    // Thickness and shape provide a visible cue in addition to color and semantics.
                    Box(Modifier.size(width = 12.dp, height = 2.dp).background(
                        if (selected) ShellColors.Forest else ShellColors.Background,
                        RoundedCornerShape(8.dp),
                    ))
                }
            }
        }
    }
}

@Composable
private fun Disclosure() {
    Text(stringResource(R.string.fixture_disclosure),
        style = MaterialTheme.typography.labelMedium, color = ShellColors.Muted)
}

@Composable
private fun HomeContent(
    port: ShellReadPort,
    space: Space,
    locale: Locale,
    manualFocus: FocusRequester,
    onManual: () -> Unit,
    open: (Destination) -> Unit,
) {
    val home = port.home(space)
    Hero(
        stringResource(R.string.balance),
        home.accountBalance?.display(locale) ?: stringResource(R.string.unavailable),
        stringResource(if (home.accountBalance == null) R.string.balance_unavailable else R.string.balance_scope),
        compact = true,
    )
    Column(Modifier.fillMaxWidth(), horizontalAlignment = Alignment.CenterHorizontally) {
        Button(
            onClick = onManual,
            modifier = Modifier.fillMaxWidth().heightIn(min = 52.dp).focusRequester(manualFocus),
            shape = RoundedCornerShape(12.dp),
        ) {
            Glyph(R.drawable.ic_add, Modifier.size(20.dp), ShellColors.Surface)
            Text(
                stringResource(R.string.manual_entry), Modifier.padding(start = 8.dp),
                style = MaterialTheme.typography.labelLarge,
            )
        }
        Spacer(Modifier.height(12.dp))
    }
    val nextSample = port.payments(space).scheduled.firstOrNull()
    if (nextSample != null) {
        Section(stringResource(R.string.attention))
        Card {
            Row(
                Modifier.fillMaxWidth().heightIn(min = 48.dp)
                    .clickable(role = Role.Button) { open(Destination.Payments) }
                    .padding(horizontal = 12.dp, vertical = 8.dp),
                horizontalArrangement = Arrangement.spacedBy(12.dp),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                IconTile(R.drawable.ic_due)
                Column(Modifier.weight(1f)) {
                    Text(stringResource(R.string.upcoming_payment_sample), style = MaterialTheme.typography.titleSmall)
                    Text(
                        nextSample.amount.display(locale, wholeIfExact = true),
                        style = MaterialTheme.typography.bodyMedium, color = ShellColors.Muted,
                    )
                }
                Glyph(R.drawable.ic_disclosure, Modifier.size(20.dp))
            }
        }
    }
    Row(
        Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(12.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Box(Modifier.weight(1f)) { Section(stringResource(R.string.recent_activity)) }
        if (home.recentActivity != null) {
            Box(
                Modifier.widthIn(min = 48.dp, max = 110.dp).heightIn(min = 48.dp)
                    .clip(RoundedCornerShape(12.dp))
                    .clickable(role = Role.Button) { open(Destination.Activity) }.padding(4.dp),
                contentAlignment = Alignment.Center,
            ) {
                Text(stringResource(R.string.see_all), style = MaterialTheme.typography.labelLarge,
                    color = ShellColors.Muted)
            }
        }
    }
    if (home.recentActivity == null) {
        Note(stringResource(R.string.activity_unavailable))
    } else {
        ActivityRows(home.recentActivity.asReversed(), locale)
    }
}

@Composable
private fun ActivityContent(port: ShellReadPort, space: Space, locale: Locale) {
    val rows = port.activity(space)
    if (rows == null) {
        Note(stringResource(R.string.activity_unavailable))
    } else {
        Section(localDate(port.asOf, locale))
        ActivityRows(rows.asReversed(), locale)
    }
}

@Composable
private fun ActivityRows(rows: List<ActivityRow>, locale: Locale) {
    Card {
        rows.forEachIndexed { index, row ->
            if (index > 0) Divider()
            ReadRow(
                title = stringResource(if (row.kind == EntryKind.Opening) R.string.opening else R.string.expense),
                subtitle = localDate(row.date, locale),
                amount = row.delta.display(locale),
                leading = {
                    IconTile(
                        when (row.kind) {
                            EntryKind.Opening -> R.drawable.ic_opening_balance
                            EntryKind.Expense -> R.drawable.ic_expense
                        },
                    )
                },
                alignAmountToEnd = true,
            )
        }
    }
}

@Composable
private fun PaymentsContent(port: ShellReadPort, space: Space, locale: Locale) {
    val preview = port.payments(space)
    Hero(
        stringResource(R.string.next_30),
        preview.referenceTotal?.display(locale, wholeIfExact = true) ?: stringResource(R.string.unavailable),
        stringResource(if (preview.referenceTotal == null) R.string.payment_unavailable else R.string.payment_sample_basis),
    )
    val dates = preview.scheduled
    if (dates.isNotEmpty()) {
        dates.groupBy { it.date.month }.forEach { (month, rows) ->
            Section(month.getDisplayName(TextStyle.FULL, locale))
            Card {
                rows.forEachIndexed { index, row ->
                    if (index > 0) Divider()
                    ReadRow(
                        title = stringResource(
                            when (row.id) {
                                "fx.s06.internet" -> R.string.internet
                                "fx.s06.school" -> R.string.school
                                "fx.s06.car" -> R.string.car
                                else -> error("Unsupported scheduled sample: ${row.id}")
                            },
                        ),
                        subtitle = stringResource(R.string.due_date, localDate(row.date, locale)),
                        amount = row.amount.display(locale, wholeIfExact = true),
                        leading = {
                            Box(
                                Modifier.sizeIn(minWidth = 40.dp, minHeight = 40.dp).clip(RoundedCornerShape(12.dp))
                                    .background(ShellColors.Soft).clearAndSetSemantics {},
                                contentAlignment = Alignment.Center,
                            ) {
                                Text(
                                    DateTimeFormatter.ofPattern("d", locale)
                                        .withDecimalStyle(DecimalStyle.of(locale)).format(row.date),
                                    Modifier.padding(horizontal = 4.dp),
                                    style = MaterialTheme.typography.titleMedium, color = ShellColors.Forest,
                                )
                            }
                        },
                    )
                }
            }
        }
    }
    if (preview.priorReferenceAmount != null || preview.bookingObligation != null) {
        Section(stringResource(R.string.payment_status))
        Card {
            preview.priorReferenceAmount?.let {
                ReadRow(
                    stringResource(R.string.prior_internet), stringResource(R.string.status_unavailable),
                    it.display(locale, wholeIfExact = true),
                )
            }
            preview.bookingObligation?.let {
                ReadRow(
                    stringResource(R.string.booking_obligation), stringResource(R.string.booking_due_unavailable),
                    it.display(locale, wholeIfExact = true),
                )
            }
        }
    }
}

@Composable
private fun InsightsContent(port: ShellReadPort, space: Space, locale: Locale) {
    val preview = port.insights(space)
    Text(stringResource(R.string.fixture_date, localDate(port.asOf, locale)),
        style = MaterialTheme.typography.bodySmall, color = ShellColors.Muted)
    if (preview.accountBalance != null) {
        Hero(
            stringResource(R.string.personal_insight_title),
            preview.accountBalance.display(locale),
            stringResource(R.string.balance_scope),
        )
        Note(stringResource(R.string.personal_insight_unavailable))
    } else {
        Section(stringResource(R.string.rental_insight_title))
        Card {
            preview.gaps.forEachIndexed { index, gap ->
                if (index > 0) Divider()
                when (gap) {
                    MetricGap.EligibleNights -> ReadRow(stringResource(R.string.occupancy), stringResource(R.string.occupancy_gap))
                    MetricGap.HistoryOrBasis -> ReadRow(stringResource(R.string.yield), stringResource(R.string.yield_gap))
                }
            }
        }
    }
}

@Composable
private fun Hero(title: String, value: String, detail: String, compact: Boolean = false) {
    Column(
        Modifier.fillMaxWidth().clip(RoundedCornerShape(24.dp)).background(ShellColors.Forest)
            .padding(horizontal = 16.dp, vertical = if (compact) 8.dp else 16.dp),
        verticalArrangement = Arrangement.spacedBy(if (compact) 4.dp else 8.dp),
    ) {
        Text(title, style = MaterialTheme.typography.bodyMedium, color = ShellColors.Mint)
        Text(value, style = MaterialTheme.typography.displaySmall, color = ShellColors.Surface)
        Text(
            detail,
            style = if (compact) MaterialTheme.typography.bodySmall else MaterialTheme.typography.bodyMedium,
            color = ShellColors.Mint,
        )
    }
}

@Composable
private fun Section(title: String) {
    Text(title, Modifier.semantics { heading() }, style = MaterialTheme.typography.titleMedium,
        color = ShellColors.Forest)
}

@Composable
private fun Card(content: @Composable ColumnScope.() -> Unit) {
    Column(Modifier.fillMaxWidth().clip(RoundedCornerShape(16.dp)).background(ShellColors.Surface), content = content)
}

@Composable
private fun Divider() {
    HorizontalDivider(Modifier.padding(horizontal = 12.dp), color = ShellColors.Line)
}

@Composable
private fun Note(text: String) {
    Card {
        Text(text, Modifier.padding(16.dp), style = MaterialTheme.typography.bodyMedium, color = ShellColors.Muted)
    }
}

@Composable
private fun ReadRow(
    title: String,
    subtitle: String,
    amount: String? = null,
    leading: (@Composable () -> Unit)? = null,
    alignAmountToEnd: Boolean = false,
) {
    BoxWithConstraints(Modifier.fillMaxWidth().semantics(mergeDescendants = true) {}.padding(12.dp)) {
        val stacked = maxWidth < 300.dp || LocalDensity.current.fontScale >= 1.3f
        Row(horizontalArrangement = Arrangement.spacedBy(12.dp), verticalAlignment = Alignment.CenterVertically) {
            leading?.invoke()
            Column(Modifier.weight(1f)) {
                Text(title, style = MaterialTheme.typography.titleSmall, color = ShellColors.Forest)
                Text(subtitle, style = MaterialTheme.typography.bodyMedium, color = ShellColors.Muted)
                if (amount != null && stacked) {
                    AmountLabel(
                        amount,
                        Modifier.padding(top = 4.dp).then(
                            if (alignAmountToEnd) Modifier.fillMaxWidth() else Modifier,
                        ),
                        alignToEnd = alignAmountToEnd,
                    )
                }
            }
            if (amount != null && !stacked) AmountLabel(amount, alignToEnd = alignAmountToEnd)
        }
    }
}

@Composable
private fun AmountLabel(amount: String, modifier: Modifier = Modifier, alignToEnd: Boolean = false) {
    Text(
        amount, modifier, style = MaterialTheme.typography.titleSmall, color = ShellColors.Forest,
        textAlign = if (alignToEnd) TextAlign.End else TextAlign.Start,
    )
}

@Composable
private fun IconTile(icon: Int) {
    Box(
        Modifier.size(40.dp).clip(RoundedCornerShape(12.dp)).background(ShellColors.Soft),
        contentAlignment = Alignment.Center,
    ) {
        Glyph(icon, Modifier.size(24.dp))
    }
}

@Composable
private fun Glyph(id: Int, modifier: Modifier, color: androidx.compose.ui.graphics.Color = ShellColors.Forest) {
    Icon(painterResource(id), null, modifier, tint = color)
}

@Composable
internal fun Money.display(locale: Locale, wholeIfExact: Boolean = false): String {
    val numeric = "\u2066${number(locale, wholeIfExact)}\u2069"
    return stringResource(R.string.egp, numeric)
}

private fun localDate(date: LocalDate, locale: Locale): String =
    DateTimeFormatter.ofLocalizedDate(FormatStyle.MEDIUM)
        .withLocale(locale).withDecimalStyle(DecimalStyle.of(locale)).format(date)

private val Space.label get() = when (this) {
    Space.Personal -> R.string.personal
    Space.Rental -> R.string.rental
}

private val Destination.label get() = when (this) {
    Destination.Home -> R.string.home
    Destination.Activity -> R.string.activity
    Destination.Payments -> R.string.payments
    Destination.Insights -> R.string.insights
}

private val Destination.icon get() = when (this) {
    Destination.Home -> R.drawable.ic_home
    Destination.Activity -> R.drawable.ic_activity
    Destination.Payments -> R.drawable.ic_payments
    Destination.Insights -> R.drawable.ic_insights
}
