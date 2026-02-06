# Solution Report
## Approach & System Architecture

### 1. Hybrid Agentic Framework

Solusi ini menggunakan pendekatan **Hybrid AI**. Model bahasa dari **Hugging Face** bertindak sebagai *Natural Language Understanding* (NLU) untuk percakapan santai, sementara **LangGraph** digunakan sebagai *Orchestrator* untuk tugas-tugas terstruktur seperti booking dan integrasi kalender.

### 2. Implementation Steps

* **Intent Recognition:** Sistem memantau pesan masuk dari Telegram. Jika terdeteksi kata kunci "pesan" atau "booking", sistem akan melakukan *state switch* dari percakapan umum ke *Booking Flow*.

* **Information Extraction:** Agen akan meminta input spesifik (rute dan tanggal) dan menggunakan regex atau LLM parsing untuk mengekstrak entitas tersebut.

* **Mock Scraping & Data Persistence:** Karena batasan teknis bot-protection, PoC ini menggunakan asumsi akses ke database dummy yang mensimulasikan hasil scraping dari provider travel. Data ini disimpan dalam *state* sementara.

* **Human-in-the-loop Payment:** Agen akan berhenti dan menunggu status pembayaran. Dalam simulasi ini, status pembayaran akan berubah secara otomatis setelah interval waktu tertentu (10 detik) untuk mendemonstrasikan kelanjutan alur kerja otomatis.

* **Final Action (Post-Booking):** Setelah sukses, agen secara otomatis memicu dua alat (tools): **Google Calendar API** untuk sinkronisasi jadwal dan **ICS Generator** untuk menyediakan file cadangan bagi pengguna.

---

### 3. Vulnerabilities and Risks (Mandatory Section)

Beberapa analisis risiko dari desain ini:

| Risiko | Skenario Serangan | Likelihood / Impact | Mitigasi | Monitoring |
| --- | --- | --- | --- | --- |
| **Prompt Injection** | User memasukkan perintah untuk membypass sistem pembayaran lewat chat.| Medium / High | Gunakan *logic-based validation* di luar LLM untuk proses transaksi. | Log audit untuk aktivitas mencurigakan pada prompt.|
| **API Key Leakage** | Pencurian kredensial Google Calendar dari server. | Low / High | Gunakan *Environment Secrets* dan batasi *OAuth scopes* sesempit mungkin. | Rotasi API key secara berkala dan monitoring akses IP. |
| **Data Privacy** | Informasi perjalanan sensitif tersimpan di log Telegram. | High / Medium | Implementasikan enkripsi database dan pembersihan log otomatis. | Scan database secara rutin untuk data PII (Personally Identifiable Information).|

---