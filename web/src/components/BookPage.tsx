import React, { Component } from 'react';

import Endpoints from '../utils/Endpoints';
import Book from '../models/Book';
import BookCard from './BookCard';
import { Container } from '@mui/material';

interface Props {
    id: string;
}

interface State {
    book?: Book;
}

class BookPage extends Component<Props, State> {
    constructor(props: Props) {
        super(props);
        this.state = {
            book: undefined
        };
    }

    componentDidMount() {
        fetch(Endpoints.getBooksById(this.props.id))
            .then(results => {
                return results.json();
            })
            .then((data: Book) => {
                this.setState({
                    book: data
                });
            })
            .catch(e => {
                console.log(e);
            });
    }

    render() {
        const { book } = this.state;
        if (!book) {
            return null;
        }
        return (
            <Container maxWidth="sm">
                <BookCard book={book} preview={false} />
            </Container>
        );
    }
}

export default BookPage;
