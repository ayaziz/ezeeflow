package com.zeeflow.shell

import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Typography
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontSynthesis
import androidx.compose.ui.text.font.FontVariation
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp

internal object ShellColors {
    val Background = Color(0xFFF7F8F4)
    val Forest = Color(0xFF102B25)
    val Mint = Color(0xFFBCE9CF)
    val Ink = Color(0xFF17201C)
    val Muted = Color(0xFF52705E)
    val Surface = Color(0xFFFFFFFF)
    val Soft = Color(0xFFDCEFE1)
    val Line = Color(0xFFE4EAE3)
}

@Composable
internal fun ShellTheme(arabic: Boolean, content: @Composable () -> Unit) {
    val assets = LocalContext.current.assets
    val typography = remember(assets, arabic) {
        val weights = listOf(FontWeight.Normal, FontWeight.SemiBold, FontWeight.Bold)
        val family = if (arabic) {
            fun plex(variant: String, weight: FontWeight) = Font(
                "fonts/IBMPlexSansArabic-$variant.ttf", assets, weight = weight,
                variationSettings = FontVariation.Settings(),
            )
            FontFamily(
                plex("Regular", FontWeight.Normal),
                plex("SemiBold", FontWeight.SemiBold),
                plex("Bold", FontWeight.Bold),
            )
        } else {
            FontFamily(weights.map {
                Font("fonts/Manrope[wght].ttf", assets, weight = it,
                    variationSettings = FontVariation.Settings(FontVariation.weight(it.weight)))
            })
        }
        fun style(size: Int, weight: FontWeight = FontWeight.Normal) = TextStyle(
            fontFamily = family,
            fontWeight = weight,
            fontSynthesis = FontSynthesis.None,
            fontSize = size.sp,
            lineHeight = (size * 1.3f).sp,
            fontFeatureSettings = "tnum",
        )
        Typography(
            displaySmall = style(32, FontWeight.Bold),
            headlineSmall = style(24, FontWeight.Bold),
            titleMedium = style(18, FontWeight.Bold),
            titleSmall = style(14, FontWeight.Bold),
            bodyMedium = style(14),
            labelLarge = style(14, FontWeight.SemiBold),
            labelMedium = style(12, FontWeight.SemiBold),
            bodySmall = style(12),
        )
    }
    MaterialTheme(
        typography = typography,
        colorScheme = lightColorScheme(
            background = ShellColors.Background, onBackground = ShellColors.Ink,
            surface = ShellColors.Surface, onSurface = ShellColors.Ink,
            primary = ShellColors.Forest, onPrimary = ShellColors.Surface,
            outlineVariant = ShellColors.Line,
        ),
        content = content,
    )
}
