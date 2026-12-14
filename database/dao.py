from database.DB_connect import DBConnect
from model.artist import Artist
from model.genere import Genere


class DAO:

    @staticmethod
    def get_all_artists():

        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT *
                FROM artist a;  
                """
        cursor.execute(query)
        for row in cursor:
            artist = Artist(id=row['id'], name=row['name'])
            result.append(artist)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_all_artists_with_min_albums(min_album):

        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT *
                FROM artist a, album al
                WHERE a.id = al.artist_id
                GROUP BY a.artist_id
                HAVING COUNT(*) >= %s;  
                """
        cursor.execute(query, (min_album,))
        for row in cursor:
            artist = Artist(id=row['id'], name=row['name'])
            result.append(artist)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_generi_comuni():

        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT al1.artist_id AS artist_id1, al2.artist_id AS artist_id2, 
                       COUNT(DISTINCT t1.genre_id) AS n_genre
                FROM track t1, track t2, album al1, album al2
                WHERE t1.album_id = al1.id 
                      AND t2.album_id = al2.id 
                      AND t1.id = t2.id 
                      AND al1.artist_id > al2.artist_id
                GROUP BY al1._artist_id, al2._artist_id"""
        cursor.execute(query)
        for row in cursor:
            genere = Genere(id1=row['artist_id1'], id2=row['artist_id2'], n_genere=row['n_genre'])
            result.append(genere)
        cursor.close()
        conn.close()
        return result