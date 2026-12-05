#!/usr/bin/python3
"""Define the State model with a relationship to cities."""

from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import backref, declarative_base, relationship


Base = declarative_base()


class State(Base):
    """Represent a state and its associated cities."""

    __tablename__ = "states"

    id = Column(Integer, primary_key=True, nullable=False,
                autoincrement=True)
    name = Column(String(128), nullable=False)
    cities = relationship("City",
                          backref=backref("state", lazy="joined"),
                          cascade="all, delete-orphan",
                          lazy="joined")
