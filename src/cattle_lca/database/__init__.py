import os

# The bundled database, built by tools/build_database.py from data_sources/. The name carries the
# package version it was built for (RULES: package databases).
DATABASE_FILE = "cattle_database_0.4.0.db"


def get_local_dir():
    """Gets the directory containing this script

    Returns:
        str: full path to the the script's directory
    """
    return os.path.dirname(os.path.realpath(__file__))
