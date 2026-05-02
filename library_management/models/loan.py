from odoo import api, models, fields

class LibraryLoan(models.Model):
    _name = 'library.loan'
    _description = 'Book Loan'
    _rec_name = 'book_id'  # This makes the book title show as record name

    book_id = fields.Many2one('library.book', string="Book", required=True)
    partner_id = fields.Many2one('res.partner', string="Member", required=True)
    loan_date = fields.Date(string="Loan Date", default=fields.Date.today)
    return_date = fields.Date(string="Return Date")