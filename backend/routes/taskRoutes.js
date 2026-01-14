const express = require("express");
const router = express.Router();
const { body } = require("express-validator");
const taskController = require("../controllers/taskController");
const { authMiddleware } = require("../controllers/authController"); // Destructured import

// All routes below this line are protected
router.use(authMiddleware);

router.post("/", 
  [body("title").notEmpty().withMessage("Title is required")], 
  taskController.createTask
);

router.get("/", taskController.getTasks);
router.put("/:id", taskController.updateTask);
router.delete("/:id", taskController.deleteTask);

module.exports = router;