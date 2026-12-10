import React, { Component } from 'react';
import { Navigate } from 'react-router-dom';

import { Container, Grid } from '@mui/material';

import Book from '../models/Book';
import BookCard from './BookCard';

interface Props {
    url: string;
}

interface State {
    books: Book[];
}

class BooksList extends Component<Props, State> {
    constructor(props: Props) {
        super(props);
        this.state = {
            books: [],
        };
    }

    componentDidMount() {
        fetch(this.props.url)
            .then(results => {
                return results.json();
            })
            .then((data: Book[]) => {
                if (data.some(b => b.lang === 'ru')) {
                    data = data.filter(b => b.lang === 'ru');
                }
                const sorted = data.sort((a, b) => this.compareBySequenceAndName(a, b));
                this.setState({
                    books: sorted
                });
            })
            .catch(e => {
                console.log(e);
            });
    }

    render() {
        const { books } = this.state;

        if (books.length === 0) {
            return null;
        }

        if (books.length === 1) {
            return <Navigate to={`/books/${books[0].id}`} replace />;
        }

        return (
            <Container maxWidth="lg">
                <Grid container spacing={4}>
                    {books.map(book => (
                        <Grid key={book.id} size={{xs: 12, sm: 6, md: 4}}>
                            <BookCard book={book} preview={true} />
                        </Grid>
                    ))}
                </Grid>
            </Container>
        );
    }

    private compareBySequenceAndName(a: Book, b: Book): number {
        if (a.series && !b.series) {
            return -1;
        }
        if (!a.series && b.series) {
            return 1;
        }
        if (a.series && b.series) {
            if (a.series < b.series) {
                return -1;
            }
            if (a.series > b.series) {
                return 1;
            }
            if (a.sernum && b.sernum) {
                return Number(a.sernum) - Number(b.sernum);
            }
        }
        if (a.name < b.name) {
            return -1;
        }
        if (a.name > b.name) {
            return 1;
        }
        return 0;
    }

}

export default BooksList;
