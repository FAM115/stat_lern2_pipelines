# Statistisches Lernen 2 Pipelines

Dieser Kursteil ist unabhängig vom restlichen Statistischen Lernen 2. In diesem Abschnitt konzentrieren wir uns darauf, unsere **Datenvorverarbeitung mithilfe von Pipelines ordentlich aufzubauen**. Im ersten Teil von Statistisches Lernen hatten wir uns nur am Rande damit beschäftigt. In der Data-Science-Praxis macht die Datenvorverarbeitung jedoch in der Regel den größten Anteil der Aufwände aus.

## Pipelines

Um die Datenvorverarbeitung sauber (und vor allem reproduzierbar) durchzuführen, verwenden wir in Zukunft die ``Pipeline``-Klasse von ``sklearn``. Damit können wir verschiedene **Transformer** (so nennt ``sklearn`` die Vorverarbeitungsbausteine) und **Estimators** (so nennt ``sklearn`` die eigentlichen Vorhersagemodelle) miteinander verknüpfen.

![Example Pipeline](img/pipeline_example.png)

### Transformer

In ``sklearn``, ein Transformer ist eine Klasse, die dazu dient, Daten zu transformieren. Diese Transformationen können Reinigung (zur Vorverarbeitung der Daten), Reduzierung (zur dimensionsreduzierten Darstellung), Erweiterung (zur Kernel-Approximation) oder Generierung (zur Merkmalsextraktion) von Merkmalsrepräsentationen umfassen. Transformer verwenden in der Regel vor folgende Methoden:

* **``fit(X, y)``**: Diese Methode lernt Modellparameter aus den Trainingsdaten. X sind die Eingabedaten, und y sind die Zielvariablen (Labels).
* **``transform(X)``**: Diese Methode transformiert die Eingabedaten X basierend auf dem gelernten Modell. Zum Beispiel kann sie für die Dimensionsreduktion oder die Vorverarbeitung verwendet werden.
* **``fit_transform(X)``**: Diese Methode kombiniert das Lernen des Modells (fit) und die Transformation der Daten (transform). Sie ist praktisch, wenn beides gleichzeitig erfolgen soll.
* **``inverse_transform(X)``**: Diese Methode kehrt die Transformation um, die mit transform auf die Daten angewendet wurde. Sie ist nützlich, um die ursprünglichen Daten zurückzuerhalten.

### Estimator

Ein Estimator in ``sklearn`` ist eine Klasse, die dazu dient, Modelle für maschinelles Lernen zu erstellen. Diese Modelle werden auch als Estimatoren bezeichnet und sind als Klassen implementiert, die das objektorientierte Paradigma verwenden. Estimatoren bieten gemeinsame Methoden zur Datenverarbeitung. Estimatoren verwenden in der Regel vor allem folgende Methoden:

* **``fit(X, y)``**: Diese Methode lernt Modellparameter aus den Trainingsdaten. X sind die Eingabedaten, und y sind die Zielvariablen (Labels).
* **``predict(X)``**: Diese Methode verwendet das trainierte Modell, um Vorhersagen für neue Daten X zu treffen. Sie wird in Regressions- und Klassifikationsmodellen verwendet.

## Initialisierung

Um mit diesem Repo loszulegen, initialisiert bitte ein Virtual Environment (mit `virtualenv`) und installiert euch alle Dependencies (aus `requirements.txt`).

```shell
virtualenv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Datensätze

Ich habe für uns mehrere Datensätze vorbereitet. Alle gehören zu den "klassischen" Datensätzen aus dem Bereich des Machine Learnings. Wir werden unsere Pipeline mit dem Titanic-Datensatz entwickeln und anschließend mit den anderen Datensätzen testen.

## Lernziel

Wir wollen eine universelle Pipeline entwerfen, mit der wir in diesem und in allen zukünftigen Projekten unsere Daten vorverarbeiten können.

## Leistungsüberprüfung

In unserem Kursteil führt ihr ein Lernprotokoll, in dem ihr euren Lernfortschritt kurz mitprotokolliert (z.B. als Jupyter Notebook). Neben dem, was wir im Kurs erarbeiten bekommt ihr von mir eine kleine Aufgabe, die ihr ebenfalls dort mitprotokolliert.

## Denksportaufgabe für Teil 2

Wie kann unsere `FeatureUnion` erweitert werden, sodass wir unser `pipeline`-Objekt in eine größere Pipeline zusammen mit einem Estimator einbauen können.
