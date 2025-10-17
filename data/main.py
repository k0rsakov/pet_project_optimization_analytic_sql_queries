import duckdb
import os

files_with_data = [f for f in os.listdir('.') if os.path.isfile(f)]

files_name = []
for i in files_with_data:
    name = i.split('.')[0]
    if name not in ('main','duckdb'):
        files_name.append(name)

con = duckdb.connect('duckdb.duckdb')

con.sql(
    '''
    INSTALL postgres;
    LOAD postgres;
    '''
)

con.sql(
    """
    ATTACH 'dbname=postgres user=postgres host=localhost password=postgres' AS db (TYPE postgres);
    """
)

for file_name in files_name:
    print(f"🛬 Loading {file_name}...")
    query = f"""
        CREATE TABLE db.public.{file_name}
        AS
        SELECT * FROM read_csv_auto('{file_name}.csv');
        """

    print(query)
    con.sql(query=query)
    print(f"✅ Loaded {file_name} successfully.")

con.close()