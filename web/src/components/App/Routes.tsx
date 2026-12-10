import { Navigate, Route, Routes as RouterRoutes, useParams } from 'react-router-dom';

import Endpoints from '../../utils/Endpoints';
import Authors from '../Authors';
import BookPage from '../BookPage';
import Books from '../Books';
import BooksList from '../BooksList';
import Genres from '../Genres';

function CollectionRoute({by}: {by: 'genre' | 'author'}) {
    const {id} = useParams<'id'>();
    if (!id) {
        return null;
    }

    const url = by === 'genre' ? Endpoints.getGenresBooks(id) : Endpoints.getAuthorsBooks(id);
    return <BooksList key={url} url={url} />;
}

function BookRoute() {
    const {bookId} = useParams<'bookId'>();
    return bookId ? <BookPage key={bookId} id={bookId} /> : null;
}

export const Routes = () => (
    <RouterRoutes>
        <Route path="/" element={<Navigate to="/genres" replace />} />
        <Route path="/authors" element={<Authors />} />
        <Route path="/genres" element={<Genres />} />
        <Route path="/books" element={<Books />} />
        <Route path="/genres/:id" element={<CollectionRoute by="genre" />} />
        <Route path="/authors/:id" element={<CollectionRoute by="author" />} />
        <Route path="/books/:bookId/*" element={<BookRoute />} />
    </RouterRoutes>
);
