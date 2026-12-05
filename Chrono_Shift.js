// Parte 2 - Mapa em tiles
const TILE_SIZE = 48;
const TILE_MAP_COLUMNS = 30;
const TILE_MAP_ROWS = 12;

const TileTypePalette = {
    empty: { id: 0, name: 'Vazio', color: '#0d1220', walkable: false },
    ground: { id: 1, name: 'Solo', color: '#5f7a4d', walkable: true },
    wall: { id: 2, name: 'Parede', color: '#3b3f3d', walkable: false },
    platform: { id: 3, name: 'Plataforma', color: '#7a8e5c', walkable: true },
    decoration: { id: 4, name: 'Decoração', color: '#16314d', alpha: 0.35, walkable: false },
    hazard: { id: 5, name: 'Perigo', color: '#a63e3e', walkable: false, hazard: true }
};
const TilePaletteById = Object.values(TileTypePalette).reduce((acc, type) => {
    acc[type.id] = type;
    return acc;
}, {});

class TileMap {
    constructor(columns, rows, tileSize, layout, palette) {
        this.columns = columns;
        this.rows = rows;
        this.tileSize = tileSize;
        this.layout = layout;
        this.palette = palette;
        this.width = columns * tileSize;
        this.height = rows * tileSize;
    }

    getTile(col, row) {
        if (row < 0 || col < 0 || row >= this.rows || col >= this.columns) {
            return this.palette[0];
        }
        const id = this.layout[row][col];
        return this.palette[id] || this.palette[0];
    }

    getTileAtPixel(x, y) {
        const col = Math.floor(x / this.tileSize);
        const row = Math.floor(y / this.tileSize);
        return this.getTile(col, row);
    }

    forEachTile(callback) {
        for (let row = 0; row < this.rows; row++) {
            for (let col = 0; col < this.columns; col++) {
                callback(this.getTile(col, row), col, row);
            }
        }
    }

    draw(ctx, camera = { x: 0, y: 0, width: ctx.canvas.width, height: ctx.canvas.height }) {
        const startCol = Math.max(0, Math.floor(camera.x / this.tileSize));
        const endCol = Math.min(this.columns, Math.ceil((camera.x + camera.width) / this.tileSize));
        const startRow = Math.max(0, Math.floor(camera.y / this.tileSize));
        const endRow = Math.min(this.rows, Math.ceil((camera.y + camera.height) / this.tileSize));

        for (let row = startRow; row < endRow; row++) {
            for (let col = startCol; col < endCol; col++) {
                const tile = this.getTile(col, row);
                const x = col * this.tileSize - camera.x;
                const y = row * this.tileSize - camera.y;

                ctx.save();
                ctx.globalAlpha = tile.alpha ?? 1;
                ctx.fillStyle = tile.color;
                ctx.fillRect(x, y, this.tileSize, this.tileSize);
                ctx.restore();

                if (tile.id !== 0) {
                    ctx.strokeStyle = 'rgba(0,0,0,0.12)';
                    ctx.lineWidth = 1;
                    ctx.strokeRect(x, y, this.tileSize, this.tileSize);
                }
            }
        }
    }
}

function createPhase2TileMap() {
    const layout = [
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,4,4,0,0,0,0,0,0,0,4,4,0,0,0,0,0,0,0,0,4,4,0,0,0,0,0,0],
        [0,0,0,4,4,0,0,0,0,0,0,0,4,4,0,0,0,0,0,0,0,0,4,4,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,3,3,3,0,0,0,0,0,0,3,3,3,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,5,5,5,0,0,0,0,0,0,0,0,0,5,5,5,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0],
        [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
    ];

    return new TileMap(TILE_MAP_COLUMNS, TILE_MAP_ROWS, TILE_SIZE, layout, TilePaletteById);
}

const phase2TileMap = createPhase2TileMap();

window.phase2TileMap = phase2TileMap;
window.drawPhase2TileMap = function(ctx, camera = { x: 0, y: 0, width: ctx.canvas.width, height: ctx.canvas.height }) {
    phase2TileMap.draw(ctx, camera);
};
window.getPhase2TileAtPixel = function(x, y) {
    return phase2TileMap.getTileAtPixel(x, y);
};