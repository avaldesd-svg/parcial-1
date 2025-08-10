-- Crea la tabla 'retos' en la base de datos 'tablero'
CREATE TABLE IF NOT EXISTS retos (
    id SERIAL PRIMARY KEY,
    titulo VARCHAR(100) NOT NULL,
    descripcion TEXT NOT NULL,
    categoria VARCHAR(50) NOT NULL,
    dificultad VARCHAR(10) NOT NULL CHECK (dificultad IN ('bajo','medio','alto')),
    estado VARCHAR(15) NOT NULL CHECK (estado IN ('pendiente','en proceso','completado'))
);

-- Datos de ejemplo
INSERT INTO retos (titulo, descripcion, categoria, dificultad, estado)
VALUES
('Detecta ruido en sala', 'Crear un detector simple de ruido con threshold y alerta.', 'salud', 'bajo', 'pendiente'),
('Clasificador de plantas', 'Usar ML para clasificar hojas según especie (prototipo).', 'educación', 'medio', 'en proceso'),
('Asistente de pedidos', 'Sistema que sugiera combinaciones de producto.', 'negocios', 'alto', 'completado');
