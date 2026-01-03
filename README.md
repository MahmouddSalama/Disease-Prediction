# Disease Prediction Model

An interactive Machine Learning application that predicts potential diseases based on a set of symptoms. This project provides a complete pipeline from data analysis and model training to a graphical user interface for real-time predictions.

## 🚀 Features

- **Multi-Model Support**: includes Logistic Regression, Decision Tree, and Support Vector Machine (SVM) models.
- **Extensive Symptom Base**: Predicts from over 40 different diseases based on 15 user-selected symptoms.
- **User-Friendly GUI**: A clean and simple Tkinter-based interface for effortless interaction.
- **Data Insights**: Comprehensive data analysis and visualization in the included Jupyter Notebook.

## 🛠️ Tech Stack

- **Language**: Python 3.x
- **Libraries**:
  - `Scikit-learn`: For implementing and managing ML models.
  - `Pandas` & `NumPy`: For data manipulation and processing.
  - `Tkinter`: For building the graphical user interface.
  - `Matplotlib` & `Seaborn`: For data visualization.
  - `Joblib`: For model persistence.

## 📁 Project Structure

```text
.
├── disease.ipynb           # Model training and data analysis
├── requirements.txt         # Project dependencies
├── deploy/
│   ├── main.py             # GUI application entry point
│   ├── help.py             # Prediction logic and model loading
│   ├── model_LR            # Logistic Regression model
│   ├── Model_dt            # Decision Tree model
│   ├── Model_svm           # SVM model
│   └── lables              # Label Encoder
├── data/
│   ├── Training.csv         # Training dataset
│   └── Testing.csv          # Testing dataset
└── weights/
    └── ...                 # Pre-trained model weights
```

## ⚙️ Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/disease-prediction.git
   cd disease-prediction
   ```

2. **Create a virtual environment** (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

   > [!NOTE]
   > On Linux systems, you might need to install `tkinter` separately if it's not already present:
   > `sudo apt-get install python3-tk`

## 🖥️ Usage

1. **Run the GUI application**:
   ```bash
   python deploy/main.py
   ```

2. **Interact with the App**:
   - Enter values (0 or 1) for the symptoms requested in the fields.
   - Click the **Predict** button to see the results.
   - The predicted disease will be displayed on the screen.

3. **Explore the Notebook**:
   - Open `disease.ipynb` using Jupyter Notebook or JupyterLab to view the model training process and data visualizations.

## 🤝 Contributing

Contributions are welcome! If you'd like to improve the models, UI, or extend the symptom list:
1. Fork the project.
2. Create your feature branch (`git checkout -b feature/AmazingFeature`).
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`).
4. Push to the branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
