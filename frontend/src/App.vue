<script setup>
import GameCanvas from './components/GameCanvas.vue';
import { ref, onMounted } from 'vue';
import axios from 'axios';

const highScores = ref([]);
const showMenu = ref(true);
const showGameOver = ref(false);
const finalScore = ref(0);
const playerName = ref('');

const API_URL = 'http://localhost:8000';

const fetchScores = async () => {
  try {
    const res = await axios.get(`${API_URL}/scores`);
    highScores.value = res.data;
  } catch (e) {
    console.error("Failed to fetch scores", e);
  }
};

const startGame = () => {
  showMenu.value = false;
  showGameOver.value = false;
};

const handleGameOver = async (score) => {
  finalScore.value = score;
  showGameOver.value = true;
};

const submitScore = async () => {
  if (!playerName.value) return;
  try {
    await axios.post(`${API_URL}/scores`, {
      name: playerName.value,
      score: finalScore.value
    });
    await fetchScores();
    showGameOver.value = false;
    showMenu.value = true;
    playerName.value = '';
  } catch (e) {
    console.error("Failed to submit score", e);
  }
};

onMounted(() => {
  fetchScores();
});
</script>

<template>
  <main>
    <div v-if="showMenu" class="overlay">
      <h1>BLOCK BREAKER</h1>
      <button @click="startGame" class="btn">START GAME</button>
      
      <div class="leaderboard">
        <h2>HIGH SCORES</h2>
        <ul>
          <li v-for="(s, i) in highScores" :key="i">
            <span>{{ s.name }}</span>
            <span>{{ s.score }}</span>
          </li>
        </ul>
      </div>
    </div>

    <div v-if="showGameOver" class="overlay">
      <h1>GAME OVER</h1>
      <p>Score: {{ finalScore }}</p>
      <input v-model="playerName" placeholder="Enter Name" class="input" />
      <button @click="submitScore" class="btn">SUBMIT SCORE</button>
      <button @click="() => { showGameOver = false; showMenu = true; }" class="btn secondary">MENU</button>
    </div>

    <GameCanvas v-if="!showMenu && !showGameOver" @game-over="handleGameOver" />
  </main>
</template>

<style scoped>
main {
  width: 100vw;
  height: 100vh;
  position: relative;
}

.overlay {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.85);
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  z-index: 10;
  color: #fff;
}

h1 {
  font-size: 4rem;
  color: #00f3ff;
  text-shadow: 0 0 20px #00f3ff;
  margin-bottom: 2rem;
  font-family: 'Inter', sans-serif;
}

.btn {
  padding: 1rem 2rem;
  font-size: 1.5rem;
  background: transparent;
  border: 2px solid #bc13fe;
  color: #bc13fe;
  cursor: pointer;
  transition: all 0.3s;
  text-transform: uppercase;
  letter-spacing: 2px;
  box-shadow: 0 0 10px #bc13fe;
  margin: 10px;
}

.btn:hover {
  background: #bc13fe;
  color: #fff;
  box-shadow: 0 0 30px #bc13fe;
}

.btn.secondary {
  border-color: #fff;
  color: #fff;
  box-shadow: none;
  font-size: 1rem;
}

.leaderboard {
  margin-top: 3rem;
  text-align: center;
}

ul {
  list-style: none;
  padding: 0;
}

li {
  font-size: 1.2rem;
  margin: 0.5rem 0;
  display: flex;
  justify-content: space-between;
  width: 200px;
  border-bottom: 1px solid rgba(255,255,255,0.1);
}

.input {
  padding: 10px;
  font-size: 1.2rem;
  margin-bottom: 20px;
  background: transparent;
  border: 1px solid #fff;
  color: #fff;
  text-align: center;
}
</style>
