## Q1 — District Shares and the Join

The district-level analysis covers all 126 PSLM districts. After joining the calculated remittance shares to the district map using `dist_code`, 126 map units received a value. Seven districts had fewer than 50 households, while 43 districts had an exactly zero foreign-remittance share.

## Q2.1 — Five-Class Quantile Breaks

The five-class quantile method produced the following break values:

- Minimum: 0.000000
- 20th percentile: 0.000000
- 40th percentile: 0.771188
- 60th percentile: 3.619116
- 80th percentile: 9.569704
- Maximum: 37.683269

The method produced only four distinct classes instead of five because both the minimum and the 20th percentile were zero. Since 43 districts have zero remittance shares, the repeated break value prevents five separate quantile classes.

## Q2.2 — Classification Break Values

**My Classification**

Zero-share districts were placed in a separate class. The remaining positive shares were divided into four quantile classes.

Positive-share break values:

- 0.518154
- 1.983015
- 5.259310
- 11.798010
- 37.683269

**Fisher–Jenks Classification**

The five Fisher–Jenks break values were:

- 2.746363
- 8.390238
- 15.844301
- 25.891842
- 37.683269

## Q3.1 — Provincial Foreign Remittance Shares

The weighted foreign-remittance shares by province were:

- Khyber Pakhtunkhwa: 12.7%
- Punjab (including Islamabad): 5.6%
- Sindh: 0.3%
- Balochistan: 0.4%

## Q4.1 — Focus District: Karachi Malir

- District: Karachi Malir
- District code: 309
- Number of households: 153
- Foreign-remittance share: 0.0%
- Fisher–Jenks class: 1 (lowest)

### Q2.3 — Defending My Classification Against Fisher–Jenks

My classification gives all zero-remittance districts a separate class, making it easier to identify areas where no surveyed household reported foreign remittances. The remaining districts are divided into four quantile classes, giving a more balanced distribution across positive values. Fisher–Jenks focuses on natural breaks in the data but places many districts in the lower classes and only a few in the highest classes. My classification is therefore easier to interpret for comparing zero and positive remittance shares.

### Q3.3 — What the Province Map Hides Compared with the District Map

The province map hides important differences between districts within the same province. A provincial average can make areas with very different remittance shares look similar. For example, districts in Khyber Pakhtunkhwa may have different remittance shares, but the province map gives them one average value. Therefore, the district map provides more detailed information about local variation.

### Q4.2 — Does Zero Remittance Share Mean No Household Receives Foreign Remittances?

A zero remittance share does not prove that no household in the entire district receives money from abroad. It means that none of the surveyed households reported receiving foreign remittances. In Karachi Malir, all 153 households had valid remittance information, and none reported foreign remittances. Therefore, the observed remittance share is 0.0%.

### Q5.1 — Three Weaknesses of the Fisher–Jenks Map

#1. Unequal Class Distribution

The Fisher–Jenks classification places 71 districts in the lowest class, while only 5 districts fall in the highest class. This uneven distribution makes comparisons between classes difficult.

#2. Small Sample Sizes

Seven districts have fewer than 50 surveyed households. Their remittance shares may be less reliable, but the map displays them in the same way as districts with larger samples.

#3. Geographic Area Can Be Misleading

The choropleth map gives visual importance to the size of district areas rather than the number of households. Large rural districts may attract more attention, while smaller urban districts can be less noticeable.

### Q5.2 — Explanation of the Redesigned Figure

The redesigned scatter plot shows the relationship between district remittance shares and household sample sizes. It highlights districts with fewer than 50 households using different markers and includes a vertical reference line at 50 households. This makes it easier to identify districts where remittance estimates may be less reliable because of small sample sizes. Unlike the original Fisher–Jenks choropleth map, the scatter plot clearly shows the sample size of each district alongside its remittance share. However, the redesigned figure gives up geographic information, so it does not show where districts are located. Overall, it improves the presentation by making sample-size differences more visible and helping readers interpret district shares more carefully.
