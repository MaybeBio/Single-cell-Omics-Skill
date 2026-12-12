# Create a custom color palette — BlackAndWhite

> Source: https://satijalab.org/seurat/reference/CustomPalette.html

# Create a custom color palette

Source: [R/visualization.R](https://github.com/satijalab/seurat/blob/HEAD/R/visualization.R) `CustomPalette.Rd`

Creates a custom color palette based on low, middle, and high color values

## Usage

```r
BlackAndWhite(mid = NULL, k = 50)

BlueAndRed(k = 50)

CustomPalette(low = "white", high = "red", mid = NULL, k = 50)

PurpleAndYellow(k = 50)
```

## Arguments

mid
middle color. Optional.

k
number of steps (colors levels) to include between low and high values

low
low color

high
high color

## Value

A color palette for plotting

## Examples

```r
df <- data.frame(x = rnorm(n = 100, mean = 20, sd = 2), y = rbinom(n = 100, size = 100, prob = 0.2))
plot(df, col = BlackAndWhite())

df <- data.frame(x = rnorm(n = 100, mean = 20, sd = 2), y = rbinom(n = 100, size = 100, prob = 0.2))
plot(df, col = BlueAndRed())

myPalette <- CustomPalette()
myPalette

df <- data.frame(x = rnorm(n = 100, mean = 20, sd = 2), y = rbinom(n = 100, size = 100, prob = 0.2))
plot(df, col = PurpleAndYellow())
```
