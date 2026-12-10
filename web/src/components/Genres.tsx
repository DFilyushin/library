import React, { Component } from 'react';
import { Link } from 'react-router-dom';

import {
    CircularProgress, Collapse, Divider, IconButton, List, ListItem, ListItemButton, ListItemText
} from '@mui/material';
import ExpandLess from '@mui/icons-material/ExpandLess';
import ExpandMore from '@mui/icons-material/ExpandMore';

import Endpoints from '../utils/Endpoints';
import Genre from '../models/Genre';

interface State {
    loading: boolean;
    genres: Genre[];
    expanded: string;
}

class Genres extends Component<object, State> {
    private static GenresData: Genre[] = [];

    constructor(props: object) {
        super(props);
        this.state = {
            loading: false,
            genres: [],
            expanded: ''
        };
    }

    componentDidMount() {
        if (Genres.GenresData.length) {
            this.setState({
                genres: Genres.GenresData
            });
            return;
        }

        this.setState({ loading: true });
        fetch(Endpoints.getGenres())
            .then(results => {
                return results.json();
            })
            .then((data: Genre[]) => {
                // sort genres
                const sorted = data.sort((a, b) => {
                    if (a.titles.ru < b.titles.ru) {
                        return -1;
                    }
                    if (a.titles.ru > b.titles.ru) {
                        return 1;
                    }
                    return 0;
                });

                // sort sub-genres
                sorted.forEach(g => {
                    g.sub_genres = g.sub_genres.sort((a, b) => {
                        if (a.titles.ru < b.titles.ru) {
                            return -1;
                        }
                        if (a.titles.ru > b.titles.ru) {
                            return 1;
                        }
                        return 0;
                    });
                });

                this.setState({
                    loading: false,
                    genres: sorted
                });

                Genres.GenresData = sorted;
            })
            .catch(e => {
                this.setState({loading: false});
                console.log(e);
            });
    }

    handleClick = (genre: string) => {
        this.setState(state => ({ expanded: state.expanded === genre ? '' : genre }));
    }

    render() {
        const { loading, genres, expanded } = this.state;

        if (loading) {
            return <CircularProgress sx={{m: 2}} />;
        }

        return (
            <List component="nav" sx={{width: '100%', maxWidth: 360, bgcolor: 'background.paper'}}>
            {
                genres.map(genre => {
                    return (
                        <React.Fragment key={genre.id}>
                        <ListItem
                            disablePadding
                            secondaryAction={
                                <IconButton
                                    aria-expanded={genre.id === expanded}
                                    aria-label={`Поджанры: ${genre.titles.ru}`}
                                    onClick={() => this.handleClick(genre.id)}
                                >
                                    {genre.id === expanded ? <ExpandLess /> : <ExpandMore />}
                                </IconButton>
                            }
                        >
                            <ListItemButton component={Link} to={'/genres/' + genre.id}>
                                <ListItemText primary={genre.titles.ru} secondary={genre.detailed.ru} />
                            </ListItemButton>
                        </ListItem>
                        <Divider />
                        <Collapse in={genre.id === expanded} timeout="auto" unmountOnExit>
                            <List dense={true}>
                            {
                                genre.sub_genres.map(subgenre => {
                                    return (
                                        <ListItemButton component={Link} to={'/genres/' + subgenre.id} key={subgenre.id}>
                                            <ListItemText inset primary={subgenre.titles.ru} />
                                        </ListItemButton>
                                    );
                                })
                            }
                            </List>
                        </Collapse>
                        </React.Fragment>
                    );
                })
            }
            </List>
        );
    }
}

export default Genres;
