package com.zeeflow.shell

internal enum class Space(val fixtureId: String) {
    Personal("fx.space.personal"),
    Rental("fx.space.rental"),
}

internal enum class Destination { Home, Activity, Payments, Insights }

internal data class ShellState(
    val space: Space = Space.Personal,
    val destination: Destination = Destination.Home,
    val history: List<Destination> = emptyList(),
    val spacesOpen: Boolean = false,
) {
    fun open(destination: Destination): ShellState =
        if (destination == this.destination && !spacesOpen) this
        else copy(
            destination = destination,
            history = if (destination == this.destination) history
                else history.filterNot { it == destination } + this.destination,
            spacesOpen = false,
        )

    fun choose(space: Space) = copy(space = space, spacesOpen = false)

    fun back(): ShellState? = when {
        spacesOpen -> copy(spacesOpen = false)
        history.isNotEmpty() -> copy(destination = history.last(), history = history.dropLast(1))
        else -> null
    }

    // Save identifiers only; all fixture data can be reread locally.
    fun save() = listOf(space.name, destination.name, spacesOpen.toString()) + history.map { it.name }

    companion object {
        fun restore(values: List<String>) = ShellState(
            space = Space.valueOf(values[0]),
            destination = Destination.valueOf(values[1]),
            history = values.drop(3).map(Destination::valueOf),
            spacesOpen = values[2].toBooleanStrict(),
        )
    }
}
