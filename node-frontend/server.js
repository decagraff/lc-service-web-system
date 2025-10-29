const express = require('express');
const path = require('path');
const axios = require('axios');

const app = express();
const PORT = 3000;
const PYTHON_API_URL = 'http://127.0.0.1:3001';

// Middleware
app.use(express.static('public'));
app.use(express.json());

// CORS para desarrollo
app.use((req, res, next) => {
    res.header('Access-Control-Allow-Origin', '*');
    res.header('Access-Control-Allow-Headers', 'Origin, X-Requested-With, Content-Type, Accept');
    next();
});

// Proxy routes to Python API
app.get('/api/*', async (req, res) => {
    try {
        const response = await axios.get(`${PYTHON_API_URL}${req.path}`);
        res.json(response.data);
    } catch (error) {
        console.error('Error proxying to Python API:', error.message);
        res.status(500).json({ 
            error: 'Error connecting to Python backend',
            details: error.message,
            path: req.path
        });
    }
});

// Routes principales
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

app.get('/sistema', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'sistema.html'));
});

app.get('/analisis', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'analisis.html'));
});

app.get('/resultados', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'resultados.html'));
});

// Error handler
app.use((err, req, res, next) => {
    console.error(err.stack);
    res.status(500).json({ error: 'Something went wrong!' });
});

// 404 handler
app.use((req, res) => {
    res.status(404).sendFile(path.join(__dirname, 'public', '404.html'));
});

app.listen(PORT, () => {
    console.log('🌐 LC Service Frontend Server');
    console.log('================================');
    console.log(`📍 URL: http://localhost:${PORT}`);
    console.log(`🔗 Python API: ${PYTHON_API_URL}`);
    console.log('================================');
    console.log('📄 Páginas disponibles:');
    console.log(`   • Dashboard: http://localhost:${PORT}`);
    console.log(`   • Sistema: http://localhost:${PORT}/sistema`);
    console.log(`   • Análisis: http://localhost:${PORT}/analisis`);
    console.log(`   • Resultados: http://localhost:${PORT}/resultados`);
    console.log('================================');
});