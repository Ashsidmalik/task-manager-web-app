const express = require("express");
const cors = require("cors");
const dotenv = require("dotenv");

dotenv.config();

const taskRoutes = require("./routes/taskRoutes");
const authRoutes = require("./routes/authRoutes");

const app = express();

// Middleware
app.use(cors());
app.use(express.json());

// Route Middlewares
app.use("/auth", authRoutes); // Register and Login
app.use("/tasks", taskRoutes); // CRUD Tasks (Protected)

app.get("/", (req, res) => {
  res.send("Task Manager API is running");
});

// Global error handler
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).json({
    message: "Something went wrong!",
    error: err.message
  });
});

module.exports = app;