from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from models import User, Account, Transaction

async def get_user(db: AsyncSession, username: str):
    result = await db.execute(select(User).where(User.username == username))
    return result.scalar()

async def create_user(db: AsyncSession, username: str, hashed_password: str):
    user = User(username=username, hashed_password=hashed_password)
    db.add(user)
    await db.flush()
    account = Account(user_id=user.id, balance=0)
    db.add(account)
    await db.commit()
    await db.refresh(user)
    return user

async def get_account(db: AsyncSession, user_id: int):
    result = await db.execute(select(Account).where(Account.user_id == user_id))
    return result.scalar()

async def add_transaction(db: AsyncSession, account: Account, tx_type: str, amount: float):
    if tx_type == "withdraw":
        if account.balance < amount:
            return None
        account.balance -= amount
    elif tx_type == "deposit":
        account.balance += amount
    else:
        return None
    transaction = Transaction(account_id=account.id, type=tx_type, amount=amount)
    db.add(transaction)
    await db.commit()
    await db.refresh(transaction)
    return transaction

async def get_transactions(db: AsyncSession, account_id: int):
    result = await db.execute(select(Transaction).where(Transaction.account_id == account_id))
    return result.scalars().all()