import { Routes, Route } from 'react-router-dom'; // Removed 'BrowserRouter as Router'
import NavBar from './components/navbar/navbar.jsx'; 
import './app.css'; 

// Placeholder components for the 27 algorithms/structures
const PlaceholderComponent = ({ name }) => 
    <div style={{ padding: '40px' }}>
        <h2>{name} Visualization</h2>
        <p>This is the main area for the {name} 3D R3F canvas.</p>
    </div>;

const App = () => {
    // In a real app, ALGORITHM_DATA would be imported and mapped here
    const mockRoutes = [
        { path: '/', element: <PlaceholderComponent name="Home" /> },
        { path: '/quick-sort', element: <PlaceholderComponent name="Quick Sort" /> },
        { path: '/linked-list', element: <PlaceholderComponent name="Linked List" /> },
        // ... all 27 paths defined in algorithmData.js
    ];

    return (
        // The outer <Router> is removed here!
        <div className="App-Wrapper">
            <NavBar />
            <main className="Main-Content">
                <Routes>
                    {mockRoutes.map((route, index) => (
                        <Route key={index} path={route.path} element={route.element} />
                    ))}
                </Routes>
            </main>
        </div>
        // The closing </Router> is removed here!
    );
};

export default App;