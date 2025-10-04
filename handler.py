from aiogram import Router, F
from aiogram.fsm import  state
from aiogram.fsm.context import  FSMContext
from aiogram.types import Message, CallbackQuery
from aiogram.filters.command import Command

from aiogram.fsm.state import StatesGroup, State
from keyboard import main_kb

router = Router()

class GroupBooking(StatesGroup):
    waiting_for_name  = State()
    waiting_for_quantity  = State()
    waiting_for_date = State()
    waiting_for_confirmation  = State()

@router.message(Command('start'))
async def cmd_start(message:Message):
    await message.answer('Welcome! I can book a table.', reply_markup=main_kb)

@router.callback_query(callback_data='confirm_booking')