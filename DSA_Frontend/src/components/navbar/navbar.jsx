import './nav.css';

// Mock Component for Dropdown content - replace with actual dynamic content in the app
const NavDropdown = ({ items }) => (
    <ul className="DropdownContent">
        {items.map((item, index) => (
            <li key={index} className="DropdownItem">
                {/* For production, this would be a <Link to={item.path}>... element */}
                <a href={item.path || '#'}>{item.name}</a>
                {item.subItems && <NavDropdown items={item.subItems} />}
            </li>
        ))}
    </ul>
);

// Helper function to create the nested structure based on your file paths
// In the final app, this data would come from src/config/algorithmData.js
const getNavStructure = () => ({
    algorithms: {
        name: 'Algorithms',
        children: [
            {
                name: 'Sorting',
                items: [
                    { name: 'Bubble Sort', path: '/bubble-sort' },
                    { name: 'Heap Sort', path: '/heap-sort' },
                    { name: 'Insertion Sort', path: '/insertion-sort' },
                    { name: 'Merge Sort', path: '/merge-sort' },
                    { name: 'Quick Sort', path: '/quick-sort' },
                ],
            },
            {
                name: 'Searching',
                items: [
                    { name: 'BFS', path: '/bfs' },
                    { name: 'Binary Search', path: '/binary-search' },
                    { name: 'DFS', path: '/dfs' },
                    { name: 'Linear Search', path: '/linear-search' },
                ],
            },
            {
                name: 'Patterns',
                items: [
                    { name: 'Hash Map', path: '/hash-map-pattern' },
                    { name: 'Prefix Sum', path: '/prefix-sum' },
                    { name: 'Sliding Window', path: '/sliding-window' },
                    { name: 'Two Pointers', path: '/two-pointers' },
                ],
            },
            {
                name: 'Advanced',
                items: [
                    { name: 'A Star', path: '/a-star' },
                    { name: 'Dijkstra', path: '/dijkstra' },
                    { name: 'Union Find', path: '/union-find' },
                    {
                        name: 'Backtracking',
                        subItems: [
                            { name: 'N-Queens', path: '/n-queens' },
                            { name: 'Permutations', path: '/permutations' },
                            { name: 'Subsets', path: '/subsets' },
                        ],
                    },
                ],
            },
        ],
    },
    structures: {
        name: 'Data Structures',
        children: [
            {
                name: 'Core',
                items: [
                    { name: 'Array', path: '/array' },
                    { name: 'Graph', path: '/graph' },
                    { name: 'Hash Set', path: '/hash-set' },
                    { name: 'Linked List', path: '/linked-list' },
                    { name: 'Queue', path: '/queue' },
                    { name: 'Stack', path: '/stack' },
                ],
            },
            {
                name: 'Trees',
                items: [
                    { name: 'AVL Tree', path: '/avl-tree' },
                    { name: 'Binary Tree', path: '/binary-tree' },
                ],
            },
        ],
    },
});

const NavBar = () => {
    const navData = getNavStructure();

    return (
        <nav className="NavBar-Wrapper">
            <div className="NavLogo">
                {/* Placeholder for DSA Logo/Image */}
                **DSA Visualizer**
                {/*  */}
            </div>
            <div className="navContent">
                <div className="NavList">
                    <ul className="NavItems">
                        {/* ALGORITHMS Dropdown */}
                        <li className="NavSubItems DropdownParent">
                            <a href="#">{navData.algorithms.name}</a>
                            <div className="NestedDropdown">
                                {navData.algorithms.children.map((section, index) => (
                                    <div key={index} className="NestedDropdownSection">
                                        **{section.name}**
                                        <NavDropdown items={section.items} />
                                    </div>
                                ))}
                            </div>
                        </li>

                        {/* DATA STRUCTURES Dropdown */}
                        <li className="NavSubItems DropdownParent">
                            <a href="#">{navData.structures.name}</a>
                            <div className="NestedDropdown">
                                {navData.structures.children.map((section, index) => (
                                    <div key={index} className="NestedDropdownSection">
                                        **{section.name}**
                                        <NavDropdown items={section.items} />
                                    </div>
                                ))}
                            </div>
                        </li>
                    </ul>
                </div>
            </div>
        </nav>
    );
};

export default NavBar;