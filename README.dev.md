## Adapter pattern

![](docs/diagram-adapter.png)

## Current state

The diagram below shows the actual implementation at its current state:

![](docs/classes.png)

## Alternative approaches
After discussing this idea with the engineers at the Social Sciences and Humanities section:
### Reduce complexity
If `PradoCollection` and `RKDCollection` just contain a data parser, they are just a function in disguise. Consider just using `read_prado(path)` and `read_rkd(path)`.
### Consider using `pydantic`
`pydantic` adds model validation on top of the class hierarchy.\
### Consider using `attrs`
`attrs` seems to be a lightweight alternative to `pydantic`
### Consider using `polars`
A more modern, schema + dataframe approach.
