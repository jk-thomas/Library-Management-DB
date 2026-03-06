# datatier.py
# Executes SQL queries against the given database.

import psycopg2

# select_one_row:
# Given a database connection and a SQL SELECT query,
# executes this query against the database and returns
# the first row retrieved by the query (or the empty
# tuple () if no data was retrieved). The query can
# be parameterized, in which case pass the values as
# a tuple via parameters; this parameter is optional.
# Returns: first row retrieved by the given query, or
#          () if no data was retrieved. If an error
#          occurs, a msg is output and None is returned.
def select_one_row(dbConn, sql, parameters = ()):
    dbCursor = dbConn.cursor() # retrieve database cursor

    try:
        dbCursor.execute(sql, parameters) # execute sql statement, replacing placeholders w/ values from parameters
        result = dbCursor.fetchone() # fetch row from query result
        if result is None: # query result has no rows/data
            return () # return empty tuple
        return result # return query result
    except Exception as err:
        print('select_one_row failed:', err) # print error message
        return None
    finally: # cleanup code
        dbCursor.close() # close cursor

# select_n_rows:
# Given a database connection and a SQL SELECT query,
# executes this query against the database and returns
# a list of rows retrieved by the query. If the query
# retrieves no data, the empty list [] is returned.
# The query can be parameterized, in which case pass 
# the values as a tuple via parameters; this parameter 
# is optional.
# Returns: a list of 0 or more rows retrieved by the 
#          given query; if an error occurs a msg is 
#          output and None is returned.
def select_n_rows(dbConn, sql, parameters = ()):
    dbCursor = dbConn.cursor() # retrieve database cursor

    try:
        dbCursor.execute(sql, parameters) # execute sql statement, replacing placeholders w/ values from parameters
        result = dbCursor.fetchall() # fetch rows from query result
        return result # return query result
    except Exception as err:
        print('select_n_rows failed:', err) # print error message
        return None
    finally: # cleanup code
        dbCursor.close() # close cursor

# perform_action:
# Given a database connection and a SQL action query,
# executes this query and returns the # of rows
# modified; a return value of 0 means no rows were
# updated. Action queries are typically "INSERT", 
# "UPDATE", "DELETE". The query can be parameterized,
# in which case pass the values as a list via 
# parameters; this parameter is optional.
# Returns: the # of rows modified by the query; if an 
#          error occurs a msg is output and -1 is 
#          returned. Note that a return value of 0 is
#          not considered an error --- it means the
#          query did not change the database (e.g. 
#          because the WHERE condition was false?).
def perform_action(dbConn, sql, parameters = ()):
    dbCursor = dbConn.cursor() # retrieve database cursor

    try:
        dbCursor.execute(sql, parameters) # execute sql statement, replacing placeholders w/ values from parameters
        dbConn.commit() # if transaction successful, commit the db changes
        return dbCursor.rowcount # return # of rows modified by query
    except Exception as err:
        print('perform_action failed:', err) # print error message
        return -1
    finally: # cleanup code
        dbCursor.close() # close cursor