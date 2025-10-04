from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup

main_kb = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='Arrange time')]
    [KeyboardButton(text='About')]
    [KeyboardButton(text='Cancel')]
])
confirm_inline = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Confirm', callback_data='confirm_booking')]
    [InlineKeyboardButton(text='Change', callback_data='change_booking')]
])