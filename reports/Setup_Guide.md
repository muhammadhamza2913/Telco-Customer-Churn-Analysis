# Setup Guide (Windows + Anaconda) - Part 1: Environment

This guide installs everything needed to run the project. Tested versions: **Python 3.12 + Java 21 + PySpark 3.5.3**.
PySpark 3.5.x works with Java 8, 11, 17 and 21.

## 1. Install Java (JDK)
1. Install a JDK (for example Temurin/Adoptium 17 or 21).
2. Open **Command Prompt** and check: `java -version`. A version number should appear.
3. If you get "'java' is not recognized": add the JDK `bin` folder to PATH and create an environment variable
   `JAVA_HOME` pointing to the JDK folder (e.g. `C:\Program Files\Eclipse Adoptium\jdk-17...`). Restart the terminal.

## 2. Create a Python environment (Anaconda Prompt)
```
conda create -n telco python=3.11 -y
conda activate telco
cd path\to\Telco_Customer_Churn_Project
pip install -r requirements.txt
python -m ipykernel install --user --name telco --display-name "Python (telco)"
```
`pip install pyspark` already contains Spark itself, so a separate Spark download is not required.
(If you already installed Apache Spark manually, keep using one consistent version; check with `spark.version`.)

## 3. Test PySpark
```
python -c "from pyspark.sql import SparkSession; s=SparkSession.builder.master('local[*]').getOrCreate(); print(s.version, s.range(5).count()); s.stop()"
```
Expected: the Spark version followed by `5`.

## 4. Start Jupyter
```
jupyter notebook
```
Open the `notebooks` folder and run the notebooks in order 01 -> 04 (Kernel -> Restart & Run All).
Choose the kernel **Python (telco)**.

## 5. Run everything from the terminal (optional)
```
python src\run_all.py
```

## Troubleshooting
| Problem | Fix |
|---|---|
| `JAVA_HOME is not set` | Set `JAVA_HOME` (step 1) and restart the terminal/Jupyter |
| `Python worker failed to connect back` / `Python was not found` | The project sets `PYSPARK_PYTHON` automatically. Make sure you launched Jupyter from the activated `telco` environment |
| `UnsatisfiedLinkError ... NativeIO$Windows` or `winutils.exe` / `HADOOP_HOME` errors when **writing** files | Download `winutils.exe` + `hadoop.dll` matching Hadoop 3.x, put them in `C:\hadoop\bin`, set `HADOOP_HOME=C:\hadoop`, add `%HADOOP_HOME%\bin` to PATH, restart. The cleaning notebook has a Pandas fallback for CSV/Parquet; saving the ML **model** needs winutils |
| `Unsupported class file major version` | Your Java is too new/old for the installed Spark. Use PySpark 3.5.x with Java 8/11/17/21 |
| `Port ... in use` warnings | Harmless. Spark picks another port |
| Very slow runs / out of memory | Close other programs; lower `spark.driver.memory` in `src/utils.py` |
| `ModuleNotFoundError: No module named 'utils'` | Run notebooks from inside the `notebooks` folder (open them through Jupyter in that folder) |
| `pyarrow` missing when saving the Parquet fallback | `pip install pyarrow` |
