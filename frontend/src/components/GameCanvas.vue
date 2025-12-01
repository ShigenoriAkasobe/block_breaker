<script setup>
import { ref, onMounted, onUnmounted } from 'vue';

const canvasRef = ref(null);
const emit = defineEmits(['game-over', 'score-update']);

// Game constants
const PADDLE_WIDTH = 100;
const PADDLE_HEIGHT = 15;
const BALL_RADIUS = 8;
const BRICK_ROW_COUNT = 5;
const BRICK_COLUMN_COUNT = 8;
const BRICK_PADDING = 10;
const BRICK_OFFSET_TOP = 50;
const BRICK_OFFSET_LEFT = 35;

let ctx = null;
let animationId = null;
let score = 0;
let lives = 3;

// Game State
let paddleX = 0;
let ballX = 0;
let ballY = 0;
let dx = 4;
let dy = -4;
let bricks = [];
let isGameRunning = true;

const initGame = () => {
  const canvas = canvasRef.value;
  if (!canvas) return;
  
  paddleX = (canvas.width - PADDLE_WIDTH) / 2;
  ballX = canvas.width / 2;
  ballY = canvas.height - 30;
  dx = 4;
  dy = -4;
  score = 0;
  lives = 3;
  isGameRunning = true;
  
  // Initialize bricks
  bricks = [];
  for (let c = 0; c < BRICK_COLUMN_COUNT; c++) {
    bricks[c] = [];
    for (let r = 0; r < BRICK_ROW_COUNT; r++) {
      bricks[c][r] = { x: 0, y: 0, status: 1 };
    }
  }
};

const drawBall = () => {
  ctx.beginPath();
  ctx.arc(ballX, ballY, BALL_RADIUS, 0, Math.PI * 2);
  ctx.fillStyle = '#00f3ff';
  ctx.fill();
  ctx.shadowBlur = 15;
  ctx.shadowColor = '#00f3ff';
  ctx.closePath();
  ctx.shadowBlur = 0;
};

const drawPaddle = () => {
  ctx.beginPath();
  ctx.roundRect(paddleX, canvasRef.value.height - PADDLE_HEIGHT - 10, PADDLE_WIDTH, PADDLE_HEIGHT, 5);
  ctx.fillStyle = '#bc13fe';
  ctx.fill();
  ctx.shadowBlur = 15;
  ctx.shadowColor = '#bc13fe';
  ctx.closePath();
  ctx.shadowBlur = 0;
};

const drawBricks = () => {
  for (let c = 0; c < BRICK_COLUMN_COUNT; c++) {
    for (let r = 0; r < BRICK_ROW_COUNT; r++) {
      if (bricks[c][r].status === 1) {
        const brickX = (c * (75 + BRICK_PADDING)) + BRICK_OFFSET_LEFT;
        const brickY = (r * (20 + BRICK_PADDING)) + BRICK_OFFSET_TOP;
        bricks[c][r].x = brickX;
        bricks[c][r].y = brickY;
        
        ctx.beginPath();
        ctx.roundRect(brickX, brickY, 75, 20, 3);
        // Gradient or different colors based on row
        const hue = (c * 40 + r * 20) % 360;
        ctx.fillStyle = `hsl(${hue}, 70%, 60%)`;
        ctx.fill();
        ctx.shadowBlur = 5;
        ctx.shadowColor = `hsl(${hue}, 70%, 60%)`;
        ctx.closePath();
        ctx.shadowBlur = 0;
      }
    }
  }
};

const collisionDetection = () => {
  for (let c = 0; c < BRICK_COLUMN_COUNT; c++) {
    for (let r = 0; r < BRICK_ROW_COUNT; r++) {
      const b = bricks[c][r];
      if (b.status === 1) {
        if (ballX > b.x && ballX < b.x + 75 && ballY > b.y && ballY < b.y + 20) {
          dy = -dy;
          b.status = 0;
          score++;
          emit('score-update', score);
          if (score === BRICK_ROW_COUNT * BRICK_COLUMN_COUNT) {
             // Win condition
             // For now just reset
             alert("YOU WIN! Resetting...");
             document.location.reload();
          }
        }
      }
    }
  }
};

const draw = () => {
  const canvas = canvasRef.value;
  if (!canvas || !isGameRunning) return;
  
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  
  drawBricks();
  drawBall();
  drawPaddle();
  collisionDetection();
  
  // Wall collision
  if (ballX + dx > canvas.width - BALL_RADIUS || ballX + dx < BALL_RADIUS) {
    dx = -dx;
  }
  if (ballY + dy < BALL_RADIUS) {
    dy = -dy;
  } else if (ballY + dy > canvas.height - BALL_RADIUS - 10) { // Bottom check
    if (ballX > paddleX && ballX < paddleX + PADDLE_WIDTH) {
       // Ball hit paddle
       // Add some angle variation based on where it hit
       let hitPoint = ballX - (paddleX + PADDLE_WIDTH / 2);
       dx = hitPoint * 0.15; // Simple physics
       // Ensure minimum vertical speed
       if (Math.abs(dy) < 3) dy = dy > 0 ? 3 : -3;
       dy = -dy;
    } else {
      lives--;
      if (!lives) {
        isGameRunning = false;
        emit('game-over', score);
        cancelAnimationFrame(animationId);
        return;
      } else {
        ballX = canvas.width / 2;
        ballY = canvas.height - 30;
        dx = 4;
        dy = -4;
        paddleX = (canvas.width - PADDLE_WIDTH) / 2;
      }
    }
  }
  
  ballX += dx;
  ballY += dy;
  
  animationId = requestAnimationFrame(draw);
};

const handleMouseMove = (e) => {
  const canvas = canvasRef.value;
  if (!canvas) return;
  
  const rect = canvas.getBoundingClientRect();
  const relativeX = e.clientX - rect.left;
  
  if (relativeX > 0 && relativeX < canvas.width) {
    paddleX = relativeX - PADDLE_WIDTH / 2;
  }
};

onMounted(() => {
  const canvas = canvasRef.value;
  ctx = canvas.getContext('2d');
  
  // Set canvas size
  canvas.width = 800;
  canvas.height = 600;
  
  initGame();
  draw();
  
  document.addEventListener("mousemove", handleMouseMove, false);
});

onUnmounted(() => {
  cancelAnimationFrame(animationId);
  document.removeEventListener("mousemove", handleMouseMove);
});
</script>

<template>
  <div class="game-container">
    <canvas ref="canvasRef"></canvas>
    <div class="score">Score: {{ score }} | Lives: {{ lives }}</div>
  </div>
</template>

<style scoped>
.game-container {
  position: relative;
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
  background: radial-gradient(circle at center, #1a1a2e 0%, #0f0f13 100%);
}

.score {
  position: absolute;
  top: 20px;
  left: 20px;
  color: #fff;
  font-size: 24px;
  font-weight: bold;
  text-shadow: 0 0 10px rgba(0, 243, 255, 0.5);
}
</style>
