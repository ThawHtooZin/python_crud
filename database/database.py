import sqlite3

connection = sqlite3.connect('fundingdb.db')

cursor = connection.cursor()

def view(tablename):
    data = cursor.execute(f"SELECT * FROM {tablename} ORDER BY id DESC")
    return data

def add(tablename, data):
    columns = ', '.join(data.keys())
    placeholders = ', '.join(['?' for _ in data.keys()])
    query = f"INSERT INTO {tablename} ({columns}) VALUES ({placeholders})"
    cursor.execute(query, list(data.values()))
    connection.commit()
    return "success"

def delete(tablename, id):
    data = cursor.execute(f"DELETE FROM {tablename} WHERE id = {id}")
    connection.commit()
    return data

def update(tablename, id, data):
    data = cursor.execute(f"UPDATE {tablename} SET {', '.join([f'{key} = {value}' for key, value in data.items()])} WHERE id = {id}")
    connection.commit()
    return data