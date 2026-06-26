from database.DB_connect import DBConnect
from model.Constructor import Constructor


class DAO():

    @staticmethod
    def getAllYears():
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = "SELECT distinct year FROM seasons s  ORDER BY year"

        cursor.execute(query)

        for row in cursor:
            results.append(row["year"])

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllNodes(anno1, anno2):
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT c.constructorId, c.constructorRef, c.name, c.nationality
                    FROM constructors c, results r, races ra
                    WHERE c.constructorId = r.constructorId 
                    and r.raceId = ra.raceId 
                    and ra.year between %s and %s
                    and r.position is not null
                    group by c.constructorId """

        cursor.execute(query, (anno1, anno2))

        for row in cursor:
            results.append(Constructor(row["constructorId"], row["constructorRef"], row["name"],row["nationality"]))

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllEdges(anno1, anno2, idMap):
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT c1.constructorId as id1, c2.constructorId as id2, count(d.driverId) as peso
                    FROM constructors c1, constructors c2, results r1, results r2,
                    races ra1, races ra2, drivers d
                    WHERE c1.constructorId = r1.constructorId 
                    and r1.raceId = ra1.raceId 
                    and c2.constructorId = r2.constructorId 
                    and r2.raceId = ra2.raceId
                    and r1.driverId = d.driverId 
                    and r2.driverId = d.driverId
                    and ra1.year between %s and %s
                    and ra2.year between %s and %s
                    and r1.position is not null
                    and r2.position is not null
                    and c1.constructorId < c2.constructorId 
                    group by c1.constructorId, c2.constructorId"""

        cursor.execute(query, (anno1, anno2, anno1, anno2))

        for row in cursor:
            c1 = idMap[row["id1"]]
            c2 = idMap[row["id2"]]
            peso = row["peso"]
            results.append((c1, c2, peso))

        cursor.close()
        conn.close()
        return results

