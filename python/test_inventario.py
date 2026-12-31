import sqlite3
import unittest

from inventario import cargar, crear, importar, informe


class Inventario(unittest.TestCase):
    def setUp(self):
        self.db = crear()
        self.addCleanup(self.db.close)
        cargar(self.db)
        self.fila = dict(equipo="LAB-01", parche="P01", prioridad="critica", estado="aplicado")

    def test_informe(self):
        self.assertEqual(informe(self.db), [("LAB-01", 2, 1), ("LAB-02", 1, 0), ("LAB-03", 0, 0)])

    def test_reimportacion(self):
        cargar(self.db)
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM estados").fetchone(), (6,))

    def test_cambio(self):
        importar(self.db, [self.fila])
        self.assertEqual(informe(self.db)[0], ("LAB-01", 1, 0))

    def test_reversion(self):
        antes = informe(self.db)
        with self.assertRaises(sqlite3.IntegrityError):
            importar(self.db, [self.fila, dict(self.fila, estado="invalido")])
        self.assertEqual(informe(self.db), antes)
