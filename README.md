# 🍃 Eco-Commit: Carbon Footprint Analyzer for Developers

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python)
![CodeCarbon](https://img.shields.io/badge/Powered%20By-CodeCarbon-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-lightgrey?style=for-the-badge)

> **"Code is virtual, but its impact is physical."**

**Eco-Commit** is a CLI tool designed to bring Green IT awareness to the development workflow.  
It monitors the energy consumption of your scripts in real time and converts it into estimated CO₂ emissions, helping developers optimize their code for sustainability.

---

## 📸 Demo

```text
⏱️ Execution Time: 2.4501 s
🌍 CO2 Emissions: 0.0042 mg
⚡ Energy Consumed: 0.000015 kWh
🌟 Excellent! Your code is super green!
````

---

## 🚀 Why Eco-Commit?

As software scales, so does its environmental impact.
A single inefficient loop running on millions of devices generates a massive carbon footprint.

**Eco-Commit** helps you:

* **Measure:** Quantify the energy impact of your functions or scripts
* **Visualize:** Get instant feedback in the terminal with human-readable metrics
* **Optimize:** Identify energy leaks in your code logic

---

## 🛠️ Architecture & Tech Stack

This project was built using **Python** and follows modern CLI standards.

* **[CodeCarbon](https://codecarbon.io/):** Energy and CO₂ estimation (CPU, GPU, RAM)
* **[Typer](https://typer.tiangolo.com/):** Command Line Interface framework
* **[Rich](https://github.com/Textualize/rich):** Beautiful terminal output

### Folder Structure

```bash
eco-commit/
├── src/
│   ├── core/        # Monitoring logic & calculator
│   └── main.py      # CLI entry point
├── tests/           # Unit tests
└── requirements.txt
```

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/eco-commit.git
cd eco-commit
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv .venv
source .venv/bin/activate
# On Windows:
# .venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 💻 Usage

To measure the energy consumption of any Python script (or command):

```bash
python -m src.main "python path/to/your_script.py"
```

### Example

```bash
python -m src.main "python tests/heavy_process.py"
```

---

## 🔮 Roadmap & Future Features

* [ ] History log (CSV / JSON)
* [ ] GitHub Action for PR energy checks
* [ ] Multi-language support (Node.js, Go)
* [ ] AI-powered optimization tips (Big-O analysis)

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the project
2. Create your feature branch
   `git checkout -b feature/AmazingFeature`
3. Commit your changes
   `git commit -m "Add AmazingFeature"`
4. Push to the branch
   `git push origin feature/AmazingFeature`
5. Open a Pull Request

---

## 👤 Author

**Yago Kurashiki**

Full Stack Developer | Python Enthusiast

---

<p align="center">
  Built with 💚 for a sustainable web.
</p>
