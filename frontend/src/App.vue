<template>
  <div class="dashboard-shell">
    <aside class="sidebar">
      <div class="brand-section">
        <span class="logo-icon">🧊</span>
        <h2>Smart<span>Fridge</span></h2>
      </div>

      <div class="action-card">
        <h3>Track New Item</h3>
        <p class="helper-text">Scan a photo to analyze freshness</p>
        
        <div class="button-stack">
          <label class="custom-btn secondary">
            <input type="file" @change="onFileChange" accept="image/*" hidden />
            📷 Scan Picture
          </label>

          <button 
            @click="uploadImage" 
            :disabled="!selectedFile || uploading" 
            class="custom-btn primary"
          >
            <span v-if="!uploading">➕ Add to Inventory</span>
            <span v-else>Analyzing AI...</span>
          </button>
        </div>

        <div v-if="selectedFile" class="file-preview">
          Selected: {{ selectedFile.name }}
        </div>
      </div>

      <div class="stats-footer">
        <p>Urgent Items</p>
        <div class="urgent-count">{{ urgentCount }}</div>
      </div>
    </aside>

    <main class="inventory-main">
      <header class="inventory-header">
        <h1>Live Inventory</h1>
        
      </header>

      <div v-if="inventory.length === 0" class="empty-inventory">
        <p>No items detected. Use the sidebar to add produce.</p>
      </div>

      <div class="inventory-grid">
        <div v-for="item in sortedInventory" :key="item.id" :class="['fridge-card', item.color]">
          <div class="card-inner">
            <div class="card-head">
              <span class="item-name">{{ item.item_name }}</span>
              <span class="badge">{{ item.status }}</span>
            </div>

            <div class="hero-display">
              <span class="big-num">{{ Math.floor(item.days) }}</span>
              <span class="unit-text">DAYS LEFT</span>
            </div>

            <div class="health-progress">
              <div class="progress-bar" :style="{ width: (item.days * 8) + '%' }"></div>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {
    return {
      selectedFile: null,
      uploading: false,
      inventory: []
    };
  },
  computed: {
    sortedInventory() {
      return [...this.inventory].sort((a, b) => a.days - b.days);
    },
    urgentCount() {
      return this.inventory.filter(i => i.days <= 2).length;
    }
  },
  methods: {
    onFileChange(e) {
      this.selectedFile = e.target.files[0];
    },
    async uploadImage() {
      this.uploading = true;
      const formData = new FormData();
      formData.append('file', this.selectedFile);
      try {
        const res = await axios.post('http://localhost:5000/predict', formData);
        this.inventory.push({
          id: Date.now(),
          item_name: res.data.item_name,
          days: res.data.days,
          status: res.data.status,
          color: res.data.color
        });
        this.selectedFile = null;
      } catch (err) {
        console.error("Connection error:", err);
      } finally {
        this.uploading = false;
      }
    }
  }
};
</script>

<style scoped>
/* Reset and Shell */
.dashboard-shell {
  display: flex;
  height: 100vh;
  width: 100vw;
  background: #0b0f1a;
  color: white;
  overflow: hidden;
}

/* Sidebar Alignment */
.sidebar {
  width: 350px;
  background: #161b2b;
  padding: 40px 30px;
  display: flex;
  flex-direction: column;
  border-right: 1px solid #2d334a;
  flex-shrink: 0; /* Prevents sidebar from squishing */
}

.brand-section { margin-bottom: 60px; display: flex; align-items: center; gap: 12px; }
.brand-section h2 { font-weight: 800; font-size: 1.8rem; margin: 0; }
.brand-section span { color: #4facfe; }

.action-card { background: #1f263d; padding: 25px; border-radius: 16px; border: 1px solid #323b59; }
.helper-text { font-size: 0.85rem; color: #8e96b1; margin: 10px 0 25px; }

.button-stack { display: flex; flex-direction: column; gap: 15px; }
.custom-btn {
  padding: 14px;
  border-radius: 10px;
  text-align: center;
  cursor: pointer;
  font-weight: 600;
  transition: all 0.3s ease;
  border: none;
}
.secondary { background: #2d334a; color: white; border: 1px solid #3d4663; }
.primary { background: linear-gradient(135deg, #00f2fe 0%, #4facfe 100%); color: #0b0f1a; }
.primary:disabled { opacity: 0.5; filter: grayscale(1); }

/* Main Area Alignment */
.inventory-main {
  flex-grow: 1;
  padding: 50px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
}

.inventory-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 50px;
}

.project-tag { color: #8e96b1; font-weight: 500; }

/* Grid Alignment */
.inventory-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 30px;
  align-content: start;
}

.fridge-card {
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(15px);
  border-radius: 24px;
  padding: 30px;
  border: 1px solid rgba(255, 255, 255, 0.1);
  transition: transform 0.3s ease;
}

.card-head { display: flex; justify-content: space-between; align-items: center; }
.item-name { font-size: 1.4rem; font-weight: 700; }

.hero-display { margin: 25px 0; display: flex; align-items: baseline; }
.big-num { font-size: 4.5rem; font-weight: 900; line-height: 1; }
.unit-text { font-size: 0.9rem; color: #8e96b1; margin-left: 12px; }

.health-progress { background: rgba(255, 255, 255, 0.1); height: 12px; border-radius: 6px; overflow: hidden; }
.progress-bar { height: 100%; transition: width 1s ease; }

/* Dynamic Colors */
.red .progress-bar { background: #ff4b5c; }
.red .badge { background: rgba(255, 75, 92, 0.2); color: #ff4b5c; }
.orange .progress-bar { background: #ffa41b; }
.green .progress-bar { background: #00d285; }

.badge { padding: 5px 12px; border-radius: 8px; font-size: 0.75rem; font-weight: 800; text-transform: uppercase; }

.empty-inventory { text-align: center; margin-top: 100px; color: #8e96b1; font-size: 1.1rem; }
</style>