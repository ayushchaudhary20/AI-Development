"""remove old department column

Revision ID: 4c9689505442
Revises: 869318c41ca5
Create Date: 2026-12-23 22:11:13.138051

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4c9689505442'
down_revision: Union[str, Sequence[str], None] = '869318c41ca5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
     op.drop_column('employees', 'department')


def downgrade() -> None:
    op.add_column(
        'employees',
        sa.Column('department', sa.String(length=50), nullable=True)
    )

    op.execute("""
        UPDATE employees
        SET department = department_table.name
        FROM department AS department_table
        WHERE employees.department_id = department_table.id
    """)
