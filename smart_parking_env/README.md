# 🚗 Smart Parking AI Environment (OpenEnv + RL)

## 📌 Overview

Smart Parking AI is a reinforcement learning-based environment that simulates real-world parking allocation.
An intelligent agent learns to select the best parking slot by considering availability, distance, and dynamic changes in the environment.

This project is designed to follow the **OpenEnv specification** and includes simulation, agent logic, visualization, and deployment support.

---

## 🎯 Objectives

* Minimize time to find parking
* Avoid occupied slots
* Choose nearest available slot
* Adapt decisions based on rewards (RL behavior)

---

## 🧠 Key Features

* ✅ Reinforcement Learning Environment (Python-based)
* ✅ Intelligent Agent with adaptive decision-making
* ✅ Dynamic parking slot simulation
* ✅ Reward-based optimization
* ✅ OpenEnv compatible structure
* ✅ Dockerized for reproducibility
* ✅ Interactive dashboard using Streamlit

---

## 🏗️ Project Structure

```
smart_parking_env/
│
├── my_env_v4/
│   ├── __init__.py
│   ├── env.py
│   ├── models.py
│   ├── grader.py
│
├── inference.py
├── dashboard.py
├── openenv.yaml
├── requirements.txt
├── Dockerfile
├── README.md
```

---

## 🔍 Environment Design

### Observation Space

* List of parking slots:

  * slot_id (int)
  * is_occupied (bool)
  * distance (float)
* Current location
* Time step

---

### Action Space

* Choose a parking slot (integer)

---

## 🏆 Reward Function

| Condition         | Reward             |
| ----------------- | ------------------ |
| Free & close slot | High (+1.0 approx) |
| Free but far slot | Medium             |
| Occupied slot     | Negative (-1.0)    |

👉 Encourages optimal parking decisions.

---

## 🧪 Tasks (Difficulty Levels)

| Task   | Description                     |
| ------ | ------------------------------- |
| Easy   | Select best available slot      |
| Medium | Balance distance & availability |
| Hard   | Handle dynamic slot changes     |

---

## 🤖 Agent Behavior

The agent:

* Avoids occupied slots
* Prefers nearest available slot
* Learns from negative rewards
* Improves decisions over time

---

## ⚙️ Setup Instructions

### 1️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 2️⃣ Run AI Agent (Terminal Output)

```bash
python inference.py
```

---

### 3️⃣ Run Dashboard (Visualization)

```bash
streamlit run dashboard.py
```

---

## 🧪 Sample Output

```
[START] task=easy env=smart_parking model=intelligent-agent
[STEP] step=1 action=2 reward=0.30 done=false error=null
[STEP] step=2 action=1 reward=-1.00 done=false error=null
[STEP] step=3 action=0 reward=0.95 done=false error=null
[STEP] step=4 action=0 reward=0.90 done=false error=null
[STEP] step=5 action=0 reward=1.00 done=true error=null
[END] success=true steps=5 rewards=0.30,-1.00,0.95,0.90,1.00
```

---

## 🐳 Docker Support

### Build Image

```bash
docker build -t smart-parking .
```

### Run Container

```bash
docker run smart-parking
```

---

## 🌐 Visualization Dashboard

Built using Streamlit:

* Real-time parking slots display
* Agent decisions visualization
* Reward tracking graph
* Interactive simulation

---

## 🚀 Future Enhancements

* 🔮 Predict parking availability using ML
* 🗺️ Map-based visualization (Google Maps style)
* 🚦 Traffic congestion simulation
* ⚡ EV charging slot prioritization

---

## 🏆 Hackathon Impact Statement

> “This project simulates a real-world parking optimization problem using reinforcement learning, enabling adaptive decision-making and real-time visualization for smarter urban mobility.”

---

## 👨‍💻 Author

**Shyam K S**
**Yamuna S**
**Vaisnavi D**