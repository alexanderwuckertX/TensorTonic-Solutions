# Inspect DataFrame Shape

A report says a sensor recorded 12 values. That could mean twelve readings from one instrument or four readings from each of three instruments. The **shape** tells you how those values are arranged, while the column names and types tell you what they represent.

## Rows, columns and cells

Consider a table with four rows and three fields called Site, Day and Rainfall. Its dimensions are 4 by 3, giving 12 cells. Adding a fifth observation contributes three more cells. Adding another field to the original table would contribute four.

A missing measurement still occupies a cell. If one rainfall reading is missing, there are 11 recorded entries across 12 positions. This distinction matters whenever you compare the size of a table with a count of available measurements.

## Each column has its own type

Site might hold text, Day whole numbers and Rainfall decimals. Pandas infers a **dtype**, or storage type, separately for each column. Each type belongs to its column name, so a list of types alone would leave the reader guessing which field each one describes.

The printed information summary can show names, types and nonmissing counts together. That display is useful to a person reading a notebook. The summary operation itself returns None, so a program that needs the individual measurements must obtain them from the table.

## Common mistakes to avoid

- **Swapping the dimensions** gives the same cell total but the wrong number of observations.
- **Counting only populated cells** makes the reported size depend on missing data.
- **Reordering labels independently** can associate a type with the wrong field.