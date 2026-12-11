import os
import tempfile
import unittest

import rag_core


class TestRagCore(unittest.TestCase):
    def test_validate_select_sql_allows_select(self):
        sql = "SELECT Marca, SUM(Emplacamentos) AS total FROM emplacamentos GROUP BY 1 LIMIT 5"
        cleaned = rag_core.validate_select_sql(sql)
        self.assertTrue(cleaned.upper().startswith("SELECT"))

    def test_validate_select_sql_blocks_mutations(self):
        for bad_sql in [
            "DROP TABLE emplacamentos",
            "DELETE FROM emplacamentos",
            "INSERT INTO emplacamentos VALUES (1)",
            "SELECT * FROM emplacamentos; DROP TABLE emplacamentos",
        ]:
            with self.assertRaises(ValueError):
                rag_core.validate_select_sql(bad_sql)

    def test_build_and_query_emplacamentos_cache(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, "test_rag.duckdb")
            con = rag_core.get_connection(db_path=db_path, load_frota=False)
            try:
                rows = rag_core.execute_safe_query(
                    con,
                    "SELECT COUNT(*) AS qtd_linhas, SUM(Emplacamentos) AS total_emp FROM emplacamentos",
                )
                self.assertEqual(len(rows), 1)
                self.assertGreater(rows[0]["qtd_linhas"], 1000)
                self.assertGreater(rows[0]["total_emp"], 100000)
            finally:
                con.close()


if __name__ == "__main__":
    unittest.main()
