import { Fragment, useState } from 'react';
import { Link as RouterLink } from 'react-router-dom';
import { Box, Button, Card, CardActions, CardContent, Link, Typography } from '@mui/material';
import cyrillicToTranslit from 'cyrillic-to-translit-js';

import Endpoints from '../utils/Endpoints';
import Book from '../models/Book';
import Consts from '../utils/Consts';
import AtomicImage from './AtomicImage/AtomicImage';

interface Props {
    book: Book;
    preview: boolean;
    noLinkForAuthorId?: string;
}

const transliterator = cyrillicToTranslit();

export default function BookCard({book, preview, noLinkForAuthorId}: Props) {
    const [cardHeight, setCardHeight] = useState<number>();
    const authors = book.authors ?? [];
    const firstAuthor = authors[0];
    const fb2Link = Endpoints.getBooksContent(book.id, 'fb2');
    const slug = encodeURIComponent(transliterator.transform(book.name, '_').toLowerCase());
    const detailPath = `/books/${book.id}/${slug}`;
    const cover = (
        <AtomicImage
            src={Consts.getCoverImage(book.id)}
            title={book.name}
            header={firstAuthor && [firstAuthor.first_name, firstAuthor.last_name].filter(Boolean).join(' ')}
            footer={String(book.year)}
            onResize={preview ? (_, height) => setCardHeight(height) : undefined}
        />
    );

    return (
        <Card sx={{display: 'flex', height: preview ? cardHeight : undefined}}>
            <Box sx={preview ? undefined : {m: 2}}>
                {preview ? <a href={fb2Link} aria-label="Скачать FB2">{cover}</a> : cover}
            </Box>
            <Box sx={{display: 'flex', flexDirection: 'column', flex: 1}}>
                <CardContent sx={{flex: '1 0 auto', position: 'relative'}}>
                    <Typography component="h5" variant="h5">
                        {preview ? (
                            <Link
                                component={RouterLink}
                                to={detailPath}
                                color="inherit"
                                underline="none"
                                sx={{'&::after': {content: '""', position: 'absolute', inset: 0}}}
                            >
                                {book.name}
                            </Link>
                        ) : book.name}
                    </Typography>
                    {book.series && (
                        <Typography variant="subtitle1" color="text.secondary">
                            {book.series}{Number(book.sernum) > 0 && ': ' + book.sernum}
                        </Typography>
                    )}
                    {authors.map((author, index) => {
                        const name = [author.last_name, author.first_name, author.middle_name].filter(Boolean).join(' ');
                        return (
                            <Fragment key={author._id}>
                                {index > 0 && ', '}
                                {author._id === noLinkForAuthorId ? (
                                    <Typography variant="subtitle2">{name}</Typography>
                                ) : (
                                    <Link
                                        component={RouterLink}
                                        to={'/authors/' + author._id}
                                        variant="subtitle2"
                                        sx={{position: 'relative'}}
                                    >
                                        {name}
                                    </Link>
                                )}
                            </Fragment>
                        );
                    })}
                    {book.city && (
                        <Typography variant="subtitle1" color="text.secondary">
                            {`${book.city}, ${book.publisher}, ${book.year}`}
                        </Typography>
                    )}
                    {!preview && book.isbn && <Typography variant="caption">{`ISBN ${book.isbn}`}</Typography>}
                </CardContent>
                {!preview && (
                    <CardActions>
                        <Button variant="outlined" href={fb2Link}>Скачать FB2</Button>
                        <Button variant="outlined" href={Endpoints.getBooksContent(book.id, 'zip')}>Скачать zip</Button>
                    </CardActions>
                )}
            </Box>
        </Card>
    );
}
