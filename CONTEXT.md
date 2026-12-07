# DND

Language of the character builder and campaign app.

- **Index**: the business key of a reference entity (e.g. `fighter`).
- **SRD**: Systems Reference Document, the official 5e content we may use.
- **Reference data**: classes, races, spells and other SRD entities stored in the database.
- **Campaign**: a DM-created game that players join by code or from the open list.
- **Lobby**: a campaign's page: its characters and the way to create one.
- **DM restrictions**: campaign-level rules on character creation (not built yet).
- **Character**: a player's creation, belonging to a campaign and a user.
- **Draft**: saved partial wizard state, one per campaign and user.
- **Wizard**: the 7-step character creation flow.
- **Seed**: the job that loads reference data from Open5e v2 (D&D 2024 SRD).
- **Combat**: encounter tracking; deferred, not in the MVP.
