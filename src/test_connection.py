from snowflake.snowpark import Session

session = Session.builder.config("connection_name", "glassbox").create()
print(session.sql("SELECT CURRENT_USER(), CURRENT_ROLE(), CURRENT_WAREHOUSE()").collect())
print(session.sql("SELECT AI_COMPLETE('llama3.1-8b', 'Say hello in five words')").collect())
session.close()
