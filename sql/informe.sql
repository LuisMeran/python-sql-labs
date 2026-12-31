SELECT e.equipo,
       COUNT(CASE WHEN e.estado = 'pendiente' THEN 1 END) AS pendientes,
       COUNT(CASE WHEN e.estado = 'pendiente' AND p.prioridad = 'critica'
                  THEN 1 END) AS criticos
FROM estados AS e
JOIN parches AS p ON p.parche = e.parche
GROUP BY e.equipo
ORDER BY criticos DESC, pendientes DESC, e.equipo;
