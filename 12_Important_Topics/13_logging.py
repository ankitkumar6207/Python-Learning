# What is Logging?
# Logging means recording what your program is doing.
# Instead of using print(), professionals use the logging module.

# why we dont use print 
# Can't control log levels.
# Not saved to a file.
# Hard to debug production applications.


import logging
logging.basicConfig(level=logging.INFO)

logging.info("Application Started")
logging.warning("Low Disk Space")
logging.error("Database Connection Failed")


# Log Levels 
# Level	    Use
# DEBUG	    Detailed debugging information
# INFO	    Normal application events
# WARNING	    Something unusual but not fatal
# ERROR	    An operation failed
# CRITICAL	Serious error, application may stop


# Logging is the process of recording application events, errors, and debugging information using Python's logging module.



import logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
username = "Ankit"

logging.info(f"{username} logged in")

try:
    print(10/0)
except ZeroDivisionError:
    logging.error("Division by zero occurred")


# output 
# 2026-07-20 10:30:10 - INFO - Ankit logged in
# 2026-07-20 10:30:10 - ERROR - Division by zero occurred