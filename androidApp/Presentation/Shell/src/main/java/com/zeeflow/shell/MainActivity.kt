package com.zeeflow.shell

import android.graphics.BitmapFactory
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.SystemBarStyle
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalLayoutDirection
import androidx.compose.ui.unit.LayoutDirection

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge(
            statusBarStyle = SystemBarStyle.light(0, 0),
            navigationBarStyle = SystemBarStyle.light(0, 0),
        )
        val fixtures = resources.openRawResource(R.raw.presentation_v1).bufferedReader().use {
            bundledFixtures(it.readText())
        }
        val logo = resources.openRawResource(R.raw.zeeflow_approved_logo).use {
            checkNotNull(BitmapFactory.decodeStream(it)).asImageBitmap()
        }
        setContent {
            val arabic = LocalConfiguration.current.locales[0].language == "ar"
            CompositionLocalProvider(
                LocalLayoutDirection provides if (arabic) LayoutDirection.Rtl else LayoutDirection.Ltr,
            ) {
                ShellTheme(arabic) { FinanceShell(fixtures, logo, arabic) }
            }
        }
    }
}
