## IFC
| field | type | notes |
|-------|------|-------|
| id    | str  | space.Globalid |
| name  | str  |       |
| level | str  | via IfcRelAggregates/IfcRelContainedInSpatialStructure, optional |
| area  | float  | via IfcElementQuantity, optional |


## Rhino
| field | type | notes |
|-------|------|-------|
| id    | str  |       |
| name  | str  |       |
| type  | str  | optional |
| level | str  |       |
|area_m2| float|       |


## Spreadsheet
| field | type | notes |
|-------|------|-------|
| room_id | str  |       |
| room_name | str  |       |
| level | float  |       |
| target_area_m2 | float |       |
| department | str | optional |
| notes | str | optional |

