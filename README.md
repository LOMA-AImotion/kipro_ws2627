# kipro – WS 2026/27

Kursmaterial zum Modellieren und Lösen kombinatorischer Probleme mit Constraint Programming
in Python, mit [Google OR-Tools](https://developers.google.com/optimization) (CP-SAT-Solver).

## Einrichtung

Sie benötigen [Miniconda](https://docs.conda.io/en/latest/miniconda.html) oder eine andere conda-Installation.

1. Repository klonen und in den Ordner wechseln:

   ```bash
   git clone <URL dieses Repositorys>
   cd kipro_ws2627
   ```

2. Umgebung aus der Datei [environment.yml](environment.yml) anlegen:

   ```bash
   conda env create -f environment.yml
   ```

3. Umgebung aktivieren:

   ```bash
   conda activate kipro
   ```

Danach können Sie ein Skript aus seinem Ordner starten, z. B.:

```bash
python beispiel_ortools.py
```

Für die Notebooks öffnen Sie die `.ipynb`-Datei in VS Code oder Jupyter und wählen `kipro` als Kernel aus.

### Umgebung aktualisieren

Wenn im Laufe des Semesters neue Pakete hinzukommen, ändert sich die Datei `environment.yml`.
Holen Sie sich dann den aktuellen Stand und aktualisieren Sie Ihre Umgebung:

```bash
git pull
conda env update -f environment.yml --prune
```

### Ohne Installation: Google Colab

Die Notebooks laufen auch in [Google Colab](https://colab.research.google.com/).
Führen Sie dort zuerst in einer Zelle aus:

```python
%pip install ortools cpmpy
```
