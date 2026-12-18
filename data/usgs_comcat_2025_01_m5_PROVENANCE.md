*AI-generated draft (Claude, Anthropic) — for review. All parameters and figures are derived from version-controlled scripts and data.*

# USGS earthquake catalog query (January 2025, M5+): Provenance

No copy of these data is stored in this repository. The notebook requests them from USGS each time it runs.

## Source
U.S. Geological Survey, Earthquake Hazards Program. Advanced National Seismic System (ANSS) Comprehensive Catalog (ComCat).

## Citation
U.S. Geological Survey. (2017). *Advanced National Seismic System (ANSS) Comprehensive Catalog*. U.S. Geological Survey. https://doi.org/10.5066/F7MS3QZH

## Acknowledgment
The ANSS Comprehensive Catalog combines earthquake solutions from the USGS and contributing seismic networks.

## License
U.S. Government work, public domain.

## Query
`https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime=2025-01-01&endtime=2025-02-01&minmagnitude=5`

All events of magnitude 5 or larger from 1 January 2025 through 31 January 2025 (UTC), returned as CSV. First retrieved 18 December 2026: 152 events.

## Editing
None. The notebook plots the table as returned.

## Note
USGS revises the catalog as events are reviewed. A later run of the same query can return a slightly different count or slightly different values.

## Columns used
| name | unit | description |
|---|---|---|
| `latitude`, `longitude` | degrees | epicenter |
| `depth` | km | hypocenter depth |
| `place` | text | USGS region description |
