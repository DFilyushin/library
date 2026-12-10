import React, {Component} from 'react';

import {CircularProgress, Container, Grid} from '@mui/material';

import Book from '../models/Book';
import Endpoints from '../utils/Endpoints';
import BookCard from './BookCard';
import FindLine from './FindLine';

interface State {
    searchText: string;
    books: Book[];
    loaded: boolean;
}

class Books extends Component<object, State> {
    constructor(props: object) {
        super(props);
        this.state = {
            searchText: '',
            books: [],
            loaded: false
        };
    }

    componentDidMount() {
        document.addEventListener('keydown', this.escFunction, false);
    }

    componentWillUnmount() {
        document.removeEventListener('keydown', this.escFunction, false);
    }

    escFunction = (event: KeyboardEvent) => {
        if (event.key === 'Escape') {
            this.setState({
                searchText: '',
                books: []
            });
        }
    }

    searchBook = async (findString: string) => {
        this.setState({loaded: true});
        fetch(Endpoints.getBooksByName(findString, 15, 0))
            .then(results => {
                return results.json();
            })
            .then((data: Book[]) => {
                this.setState({
                    books: data,
                    loaded: false
                });
            })
            .catch(() => {
                this.setState({books: []});
                this.setState({loaded: false});
            });
    }

    handleSearchBook = () => {
        if (this.state.searchText) {
            this.searchBook(this.state.searchText);
        }
    }

    handleSearchChange = (event: React.ChangeEvent<HTMLInputElement>) => {
        this.setState({searchText: event.target.value});
    }

    render() {
        const {searchText, books, loaded} = this.state;
        return (
            <React.Fragment>
                <FindLine
                    searchText={searchText}
                    onClickFind={this.handleSearchBook}
                    placeholder="Поиск по названию книги"
                    onChangeField={this.handleSearchChange}
                />
                {books.length > 0 &&
                <Container maxWidth="lg">
                    <Grid container spacing={4}>
                        {books.map(book => (
                            <Grid key={book.id} size={{xs: 12, sm: 6, md: 4}}>
                                <BookCard book={book} preview={true}/>
                            </Grid>
                        ))}
                    </Grid>
                </Container>
                }
                {books.length === 0 && loaded &&
                <Container maxWidth="lg">
                    <CircularProgress/>
                </Container>
                }
            </React.Fragment>
        );
    }
}

export default Books;
