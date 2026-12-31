PRAGMA foreign_keys = ON;
CREATE TABLE equipos (equipo TEXT PRIMARY KEY NOT NULL);
CREATE TABLE parches (
    parche TEXT PRIMARY KEY NOT NULL,
    prioridad TEXT NOT NULL CHECK (prioridad IN ('critica', 'normal'))
);
CREATE TABLE estados (
    equipo TEXT NOT NULL REFERENCES equipos(equipo),
    parche TEXT NOT NULL REFERENCES parches(parche),
    estado TEXT NOT NULL CHECK (estado IN ('aplicado', 'pendiente')),
    PRIMARY KEY (equipo, parche)
);
