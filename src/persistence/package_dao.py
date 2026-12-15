from domain.travel_package import TravelPackage
from domain.destination import Destination
from persistence.connection import get_connection, get_placeholder

class PackageDAO:
    @staticmethod
    def insert(pkg: TravelPackage) -> int:
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            p = get_placeholder()
            sql_pkg = f"""
                INSERT INTO travel_packages (name, difficulty_level, total_price, available_spots, start_date, end_date)
                VALUES ({p}, {p}, {p}, {p}, {p}, {p})
            """
            cursor.execute(sql_pkg, (pkg.name, pkg.difficulty_level, pkg.total_price, pkg.available_spots, pkg.start_date, pkg.end_date))
            pkg_id = cursor.lastrowid

            sql_rel = f"INSERT INTO package_destinations (package_id, destination_id, visit_order) VALUES ({p}, {p}, {p})"
            for order, dest in pkg.destinations:
                cursor.execute(sql_rel, (pkg_id, dest.id, order))

            conn.commit()
            return pkg_id
        except Exception:
            if conn: conn.rollback()
            raise
        finally:
            if conn: conn.close()

    @staticmethod
    def find_by_id(pkg_id: int) -> TravelPackage:
        conn = get_connection()
        cursor = conn.cursor()
        p = get_placeholder()
        sql = f"SELECT id, name, difficulty_level, total_price, available_spots, start_date, end_date FROM travel_packages WHERE id = {p}"
        cursor.execute(sql, (pkg_id,))
        row = cursor.fetchone()
        if not row:
            conn.close()
            return None

        pkg = TravelPackage(row[1], row[2], row[5], row[6], row[4], total_price=row[3], pkg_id=row[0])
        sql_dest = f"""
            SELECT d.id, d.name, d.country, d.description, d.base_cost, d.active, pd.visit_order
            FROM destinations d
            INNER JOIN package_destinations pd ON d.id = pd.destination_id
            WHERE pd.package_id = {p}
            ORDER BY pd.visit_order ASC
        """
        cursor.execute(sql_dest, (pkg_id,))
        for d_row in cursor.fetchall():
            dest = Destination(d_row[1], d_row[2], d_row[3], d_row[4], active=bool(d_row[5]), dest_id=d_row[0])
            pkg._destinations.append((d_row[6], dest))
        conn.close()
        return pkg

    @staticmethod
    def list_all() -> list:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM travel_packages ORDER BY id ASC")
        ids = [r[0] for r in cursor.fetchall()]
        conn.close()
        return [PackageDAO.find_by_id(pid) for pid in ids]

    @staticmethod
    def update(pkg: TravelPackage) -> bool:
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            p = get_placeholder()
            sql = f"""
                UPDATE travel_packages
                SET name = {p}, difficulty_level = {p}, total_price = {p}, available_spots = {p}, start_date = {p}, end_date = {p}
                WHERE id = {p}
            """
            cursor.execute(sql, (pkg.name, pkg.difficulty_level, pkg.total_price, pkg.available_spots, pkg.start_date, pkg.end_date, pkg.id))
            
            cursor.execute(f"DELETE FROM package_destinations WHERE package_id = {p}", (pkg.id,))
            sql_rel = f"INSERT INTO package_destinations (package_id, destination_id, visit_order) VALUES ({p}, {p}, {p})"
            for order, dest in pkg.destinations:
                cursor.execute(sql_rel, (pkg.id, dest.id, order))
            conn.commit()
            return True
        except Exception:
            if conn: conn.rollback()
            raise
        finally:
            if conn: conn.close()

    @staticmethod
    def update_spots(pkg_id: int, new_spots: int) -> bool:
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            p = get_placeholder()
            sql = f"UPDATE travel_packages SET available_spots = {p} WHERE id = {p}"
            cursor.execute(sql, (new_spots, pkg_id))
            conn.commit()
            return cursor.rowcount > 0
        except Exception:
            if conn: conn.rollback()
            raise
        finally:
            if conn: conn.close()