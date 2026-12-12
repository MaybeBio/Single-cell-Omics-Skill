# Get the intensity and/or luminance of a color — contrast-theory

> Source: https://satijalab.org/seurat/reference/contrast-theory.html

# Get the intensity and/or luminance of a color

Source: [R/visualization.R](https://github.com/satijalab/seurat/blob/HEAD/R/visualization.R) `contrast-theory.Rd`

Get the intensity and/or luminance of a color

## Usage

```r
Intensity(color)

Luminance(color)
```

## Source

[https://stackoverflow.com/questions/3942878/how-to-decide-font-color-in-white-or-black-depending-on-background-color](https://stackoverflow.com/questions/3942878/how-to-decide-font-color-in-white-or-black-depending-on-background-color)

## Arguments

color
A vector of colors

## Value

A vector of intensities/luminances for each color

## Examples

```r
Intensity(color = c('black', 'white', '#E76BF3'))

Luminance(color = c('black', 'white', '#E76BF3'))
```
