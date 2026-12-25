# Measured results

CPython 3.13.18 arm64 . Cold worker round trip including polling, median of 20 31.54 ms. Resident timings exclude startup. Branch mean excludes divide (no tracked decision). A hit requires successful replay of original and reduced inputs. Rates aggregate tests over search time including tracing. First is median revision scoring time to first hit conditional on success, after suite generation.

Maximum shared matrix worker RSS 29.92 MiB. Hypothesis scoring worker maximum 22.75 MiB. Excludes the parent process.

## 64 examples

|Mode|Pass 1 / 50|Pass 2 / 50|Held out hits / trials|Unique / 10|Tests|Line %|Decision %|Tests/s|First µs|CPU %|
|---|---|---|---|---|---|---|---|---|---|---|
| random|33|33|62/80|8|6400|93.33|94.44|347862|7.87|100.6 |
| boundary|50|50|80/80|10|6400|100.0|100.0|351137|6.29|100.3 |
| property|44|44|78/80|9|6400|99.6|99.44|349804|6.62|99.9 |
| feedback|32|32|64/80|8|6400|94.13|95.56|274802|7.9|100.4 |
| constraint|41|41|62/80|9|6400|95.33|97.22|307367|4.12|100.4 |
| combined|50|50|80/80|10|6400|100.0|100.0|230316|7.02|100.2 |
| hypothesis|43|—|38/40|9|3200|100.0|100.0|—|8.37|— |

## 10 ms search window

|Mode|Pass 1 / 50|Pass 2 / 50|Held out hits / trials|Unique / 10|Tests|Line %|Decision %|Tests/s|First µs|CPU %|
|---|---|---|---|---|---|---|---|---|---|---|
| random|50|50|80/80|10|357928|100.0|100.0|355509|14.79|99.9 |
| boundary|50|50|80/80|10|358211|100.0|100.0|354956|7.29|99.9 |
| property|50|50|80/80|10|195466|100.0|100.0|194803|9.25|99.8 |
| feedback|50|50|80/80|10|147510|100.0|100.0|147121|15.4|99.9 |
| constraint|50|50|80/80|10|351092|100.0|100.0|348128|7.65|99.9 |
| combined|50|50|80/80|10|142395|100.0|100.0|142038|8.52|99.9 |

## Fixed suite detections and mutations

Each cell counts hits across five seeds on pass one. Mutation uses the combined seed-zero suite.

|Program|Category|random|boundary|property|feedback|constraint|combined|hypothesis|Mutation counts|
|---|---|---|---|---|---|---|---|---|---|
| gate|boundary|2|5|0|0|5|5|0|{'killed': 5} |
| compare|comparison|0|5|5|0|5|5|5|{'killed': 10} |
| reset|state|5|5|5|5|5|5|5|{'killed': 6} |
| digits|parsing|0|5|4|1|0|5|3|{'killed': 11} |
| divide|exception|1|5|5|1|1|5|5|{'killed': 4} |
| unique|ordering|5|5|5|5|5|5|5|{'killed': 4} |
| ceil|arithmetic|5|5|5|5|5|5|5|{'suspected': 3, 'killed': 8} |
| field|parsing|5|5|5|5|5|5|5|{'killed': 4} |
| wallet|state|5|5|5|5|5|5|5|{'killed': 4, 'survived': 2} |
| wrap|arithmetic|5|5|5|5|5|5|5|{'killed': 10, 'survived': 4} |

Pooled {'killed': 66, 'suspected': 3, 'survived': 6} score 0.9167

## Fixed combined campaign

Alerts 0 of 6400 control checks. Replays 100 . Total compact JSON bytes before, after, predicate calls 574 564 488

|Order|Suite size total|By test 1|By 5|By 16|Ever|Median µs to hit|
|---|---|---|---|---|---|---|
| ordinary|6400|30|52|94|100|6.69 |
| shuffle|6400|28|56|76|100|6.31 |
| priority|6400|58|82|94|100|1.37 |
| reduced|190|58|82|82|82|1.21 |

Revision contract checks per second 712937 including relation calls. Median search plus first scoring hit 0.2477 ms.

The six survivors are likely equivalent by inspection. Only the three unary suspects were excluded by the predefined rule. See [review](review.md).

 seconds p50/95/99 ms per 64 examples (nearest rank) 0.2435 0.415 0.457

 scoring p50/95/99 ms per 64 examples (nearest rank) 0.0554 0.2251 0.2414

Timed search maximum ms 12.114 max tests 7694 nonunique draws 59684

All rows including external comparator, false alerts / checks 0 / 1594202 and invalid inputs 0
