# Determine text color based on background color — BGTextColor

> Source: https://satijalab.org/seurat/reference/BGTextColor.html

# Determine text color based on background color

Source: [R/visualization.R](https://github.com/satijalab/seurat/blob/HEAD/R/visualization.R) `BGTextColor.Rd`

Determine text color based on background color

## Usage

```r
BGTextColor(
  background,
  threshold = 186,
  w3c = FALSE,
  dark = "black",
  light = "white"
)
```

## Source

[https://stackoverflow.com/questions/3942878/how-to-decide-font-color-in-white-or-black-depending-on-background-color](https://stackoverflow.com/questions/3942878/how-to-decide-font-color-in-white-or-black-depending-on-background-color)

## Arguments

background
A vector of background colors; supports R color names and hexadecimal codes

threshold
Intensity threshold for light/dark cutoff; intensities greater than `theshold` yield `dark`, others yield `light`

w3c
Use [W3C](https://www.w3.org/TR/WCAG20/) formula for calculating background text color; ignores `threshold`

dark
Color for dark text

light
Color for light text

## Value

A named vector of either `dark` or `light`, depending on `background`; names of vector are `background`

## Examples

```r
BGTextColor(background = c('black', 'white', '#E76BF3'))
```
