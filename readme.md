# 🚀 EdgeServe CDN — Simple Simulation

## 📌 Project Overview

EdgeServe CDN is a **beginner-friendly simulation of a Content Delivery Network (CDN)** built in Python.
It demonstrates how modern CDNs improve performance using **caching, edge servers, and routing strategies**.

This project models:

* 📦 **Edge Cache** using **LRU (Least Recently Used)** + **TTL (Time-To-Live)**
* 🌐 **Origin Server** (main backend)
* ⚡ **Edge Servers** (distributed caching nodes)
* 🔁 **Router** using **Round Robin load balancing**

The goal is to understand how requests are served efficiently using caching mechanisms and distributed systems.

---

## ⚙️ Features

* ✅ LRU-based cache eviction
* ⏳ TTL-based cache expiration
* 🌍 Multiple edge servers (Mumbai, Delhi, US)
* 🔁 Round Robin request routing
* 📊 Cache performance tracking (Hit/Miss ratio)
* 🧪 Simulation of real-world CDN behavior

---

## 🧰 Dependencies

This project uses only Python standard libraries:

* `time`
* `random`
* `collections (OrderedDict)`

👉 No external libraries required.

---

## 🛠️ Setup Instructions

1. Ensure Python is installed (Python 3.8+ recommended)
2. Clone the repository:

   ```bash
   git clone https://github.com/your-username/edgeserve-cdn.git
   cd edgeserve-cdn
   ```
3. (Optional) Create a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate   # Mac/Linux
   venv\Scripts\activate      # Windows
   ```

---

## ▶️ Execution Steps

Run the Python script or notebook:

```bash
python your_script_name.py
```

OR open the Jupyter Notebook:

```bash
jupyter notebook
```

Then run all cells step by step.

---

## 🔄 How It Works

1. **Client sends request** for content (e.g., video/image)
2. **Router** assigns request to an edge server (Round Robin)
3. **Edge Server checks cache**:

   * ✅ HIT → serve instantly
   * ❌ MISS → fetch from origin server
4. Content is stored in cache for future use

---

## 📊 Cache Behavior

* **LRU Eviction**
  Removes least recently used items when cache is full

* **TTL Expiry**
  Automatically removes expired content after a fixed time

* **Cache Metrics**

  * Hit Count
  * Miss Count
  * Hit Ratio (%)

---

## 🌍 Simulation Details

* 3 Edge Servers:

  * Edge-Mumbai 🇮🇳
  * Edge-Delhi 🇮🇳
  * Edge-US 🇺🇸

* Cache Configuration:

  * Capacity: 3 items per edge
  * TTL: 5 seconds

* 15 random client requests simulated

---

## 🧠 Key Learnings

* Difference between **Cache HIT vs MISS**
* Importance of **distributed caching**
* How **load balancing (Round Robin)** works
* Why same content may exist in multiple edge servers
* Trade-offs between **performance and consistency**

---

## 📌 Example Output

```
[Edge-Mumbai] Cache MISS for 'video1' -> asking origin server
[Edge-Delhi] Cache HIT for 'video1'
(cache full -> removed 'image2')
```

---

## 🚀 Future Improvements

* 🔐 Add authentication-based caching (cookies, headers)
* 🌐 Geo-based routing (nearest edge instead of round robin)
* 📦 Redis or in-memory distributed cache
* 📊 Visualization dashboard for metrics
* ☁️ Docker + Kubernetes deployment

---

## 📖 Conclusion

This project provides a **hands-on understanding of CDN fundamentals**, including caching strategies, request routing, and distributed system design — inspired by real-world systems like Cloudflare and Akamai.

---
