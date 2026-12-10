import React, {Component} from 'react';
import {Link} from 'react-router-dom';
import {CircularProgress, Container, List, ListItemButton, ListItemText} from '@mui/material';

import FindLine from './FindLine';
import Endpoints from '../utils/Endpoints';
import Author from '../models/Author';

interface State {
    searchText: string;
    authors: Author[];
    loaded: boolean;
}

class Authors extends Component<object, State> {
    constructor(props: object) {
        super(props);
        this.state = {
            searchText: '',
            authors: [],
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
                authors: []
            });
        }
    }

    handleSearchChange = (event: React.ChangeEvent<HTMLInputElement>) => {
        this.setState({searchText: event.target.value});
    }

    findAuthors = async (textString: string) => {
        this.setState({loaded: true});
        fetch(Endpoints.getAuthorsStartWith(textString, 15, 0))
            .then(results => {
                return results.json();
            })
            .then((data: Author[]) => {
                this.setState({
                    authors: data,
                    loaded: false
                });
            })
            .catch(() => {
                this.setState({authors: [], loaded: false});
            });
    }

    handleSearchAuthor = () => {
        if (this.state.searchText) {
            this.findAuthors(this.state.searchText);
        }
    }

    render() {
        const {searchText, authors, loaded} = this.state;
        return (
            <React.Fragment>
                <FindLine
                    searchText={searchText}
                    onClickFind={this.handleSearchAuthor}
                    placeholder="Поиск по фамилии имени автора"
                    onChangeField={this.handleSearchChange}
                />
                {authors.length > 0 &&
                <List sx={{pt: 5, width: '100%', bgcolor: 'background.paper'}}>
                    {
                        authors.map((author) => {
                            return (
                                <ListItemButton component={Link} to={'/authors/' + author.id} key={author.id}>
                                    <ListItemText>{author.last_name} {author.first_name} {author.middle_name}</ListItemText>
                                </ListItemButton>
                            );
                        })
                    }
                </List>
                }
                {authors.length === 0 && loaded &&
                <Container maxWidth="lg">
                    <CircularProgress/>
                </Container>
                }
            </React.Fragment>
        );
    }
}

export default Authors;
