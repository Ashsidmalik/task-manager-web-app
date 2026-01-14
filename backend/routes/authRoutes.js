const express = require('express');
const router = express.Router();
const { register, login } = require('../controllers/authController');

// URL: /auth/register
router.post('/register', register);

// URL: /auth/login
router.post('/login', login);

module.exports = router;