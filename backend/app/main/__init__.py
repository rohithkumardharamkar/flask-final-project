import click
from flask.cli import with_appcontext
from app.main.seeders.initial_seeder import seed_initial_data


@click.command("seed-initial")
@with_appcontext
def seed_initial_command():
    """Seed roles, genders, and an admin user into the database."""
    seed_initial_data()
