from odoo import models, fields

class LibraryBook(models.Model):
    _name = 'library.book'
    _description = 'Library Book'

    title = fields.Char(required=True)
    author = fields.Char()
    isbn = fields.Char()
    publication_date = fields.Date()

    genre = fields.Selection([
        ('fiction', 'Fiction'),
        ('nonfiction', 'Non-Fiction'),
        ('science', 'Science'),
        ('history', 'History'),
    ])

    status = fields.Selection([
        ('available', 'Available'),
        ('borrowed', 'Borrowed'),
        ('lost', 'Lost'),
    ], default='available')

    def action_toggle_status(self):
        for record in self:
            if record.status == 'available':
                record.status = 'borrowed'
            else:
                record.status = 'available'