import org.gradle.api.file.DirectoryProperty
import org.gradle.api.file.RegularFileProperty
import org.gradle.api.tasks.InputFile
import org.gradle.api.tasks.OutputDirectory
import org.gradle.api.tasks.PathSensitive
import org.gradle.api.tasks.PathSensitivity
import java.awt.image.BufferedImage
import java.nio.file.Files
import java.nio.file.StandardCopyOption
import java.security.MessageDigest
import javax.imageio.ImageIO

plugins {
    id("com.android.application") version "8.11.1"
    id("org.jetbrains.kotlin.android") version "2.2.21"
    id("org.jetbrains.kotlin.plugin.compose") version "2.2.21"
}

android {
    namespace = "com.zeeflow.shell"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.zeeflow.shell"
        minSdk = 34
        targetSdk = 35
        versionCode = 1
        versionName = "0.1"
    }

    buildFeatures {
        compose = true
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
}

kotlin {
    jvmToolchain(17)
}

dependencies {
    implementation("androidx.activity:activity-compose:1.10.1")
    implementation("androidx.compose.foundation:foundation:1.8.3")
    implementation("androidx.compose.ui:ui:1.8.3")
    implementation("androidx.compose.material3:material3:1.3.2")
    constraints {
        // Material 3's two older transitive requests align with the verified local Compose artifacts.
        implementation("androidx.compose.material:material-icons-core:1.7.8")
        implementation("androidx.compose.material:material-ripple:1.8.3")
    }
    testImplementation("junit:junit:4.13.2")
}

// Reuse immutable repository sources as raw resources, without rewriting/duplicating them.
abstract class ShellResources : DefaultTask() {
    @get:InputFile
    @get:PathSensitive(PathSensitivity.NONE)
    abstract val logo: RegularFileProperty

    @get:InputFile
    @get:PathSensitive(PathSensitivity.NONE)
    abstract val fixture: RegularFileProperty

    @get:OutputDirectory
    abstract val outputDirectory: DirectoryProperty

    @TaskAction
    fun copyPinnedInputs() {
        val raw = outputDirectory.get().dir("raw").asFile.toPath()
        Files.createDirectories(raw)
        copy(logo, raw.resolve("zeeflow_approved_logo.png"),
            "555999cf979c703249ba9e03ed8633007f948e9fca0c83c2335cf446f80cdac7")
        removeWhiteMatte(raw.resolve("zeeflow_approved_logo.png").toFile())
        copy(fixture, raw.resolve("presentation_v1.json"),
            "a4a072464bc6ce30495e13bd4f34bc843448c15ce0e033d6f547d0bdb43ddb28")
    }

    // Leave the approved raster intact; remove only its white matte in the packaged copy.
    private fun removeWhiteMatte(file: java.io.File) {
        val source = ImageIO.read(file)
        val image = BufferedImage(source.width, source.height, BufferedImage.TYPE_INT_ARGB)
        for (y in 0 until source.height) for (x in 0 until source.width) {
            val pixel = source.getRGB(x, y)
            val r = (pixel ushr 16) and 255
            val g = (pixel ushr 8) and 255
            val b = pixel and 255
            val matte = ((minOf(r, g, b) - 160) * 255 / 88).coerceIn(0, 255)
            val opacity = 255 - matte
            if (opacity == 0) continue
            fun channel(value: Int) = ((value - matte) * 255 / opacity).coerceIn(0, 255)
            val alpha = (pixel ushr 24) * opacity / 255
            image.setRGB(x, y, (alpha shl 24) or (channel(r) shl 16) or (channel(g) shl 8) or channel(b))
        }
        check(ImageIO.write(image, "png", file)) { "Could not write the transparent logo" }
    }

    private fun copy(input: RegularFileProperty, target: java.nio.file.Path, expected: String) {
        val source = input.get().asFile
        val sum = MessageDigest.getInstance("SHA-256").digest(source.readBytes())
            .joinToString("") { "%02x".format(it) }
        check(sum == expected) { "Unexpected SHA-256 for ${source.name}: $sum" }
        Files.copy(source.toPath(), target, StandardCopyOption.REPLACE_EXISTING)
    }
}

val shellResources = tasks.register<ShellResources>("copyShellResources") {
    logo.set(layout.projectDirectory.file("../../../docs/brand/ZeeFlow_Approved_Logo.png"))
    fixture.set(layout.projectDirectory.file("../../../docs/ui-proposals/fixtures/presentation-v1.json"))
    outputDirectory.set(layout.buildDirectory.dir("generated/shellResources"))
}

androidComponents.onVariants { variant ->
    variant.sources.res?.addGeneratedSourceDirectory(shellResources, ShellResources::outputDirectory)
}
