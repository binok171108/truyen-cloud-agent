// Mê Cung Ruột Non
export const CHAPTER_SCRIPT = {
 "n": 6,
 "id": "cothe-ch06",
 "v": 2,
 "icon": "🍚",
 "cast": [
  "lichnho",
  "deoem",
  "minh",
  "loikhuan"
 ],
 "props": {
  "object1": {
   "model": "comTrang",
   "zone": "a",
   "at": [
    -12,
    0.74,
    -0.61
   ],
   "scale": 1.18,
   "hidden": true
  },
  "page1": {
   "model": "trangbay",
   "zone": "a",
   "at": [
    -12.38,
    1.48,
    -0.84
   ],
   "scale": 1.2,
   "hidden": true
  },
  "ship1": {
   "model": "tau",
   "zone": "a",
   "at": [
    -12.38,
    1.62,
    -1.4
   ],
   "scale": 0.57,
   "hidden": true
  },
  "object2": {
   "model": "ruot",
   "zone": "b",
   "at": [
    0,
    0.74,
    -0.61
   ],
   "scale": 1.68,
   "hidden": true
  },
  "ship2": {
   "model": "tau",
   "zone": "b",
   "at": [
    -0.38,
    1.62,
    -1.4
   ],
   "scale": 0.57,
   "hidden": true
  },
  "map": {
   "model": "thanNguoi",
   "zone": "b",
   "at": [
    0,
    0.74,
    -0.94
   ],
   "scale": 1.27,
   "hidden": true
  },
  "object3": {
   "model": "ruot",
   "zone": "b",
   "at": [
    0,
    0.74,
    -0.61
   ],
   "scale": 1.68,
   "hidden": true
  },
  "ship3": {
   "model": "tau",
   "zone": "b",
   "at": [
    -0.38,
    1.62,
    -1.4
   ],
   "scale": 0.57,
   "hidden": true
  },
  "side3": {
   "model": "chatBo",
   "zone": "b",
   "at": [
    0.61,
    0.41,
    -0.28
   ],
   "scale": 1.16,
   "hidden": true
  },
  "object4": {
   "model": "loikhuan",
   "zone": "c",
   "at": [
    12,
    0.74,
    -0.61
   ],
   "scale": 1.68,
   "hidden": true
  },
  "ship4": {
   "model": "tau",
   "zone": "c",
   "at": [
    11.62,
    1.62,
    -1.4
   ],
   "scale": 0.57,
   "hidden": true
  },
  "side4": {
   "model": "mam",
   "zone": "c",
   "at": [
    12.61,
    0.41,
    -0.28
   ],
   "scale": 0.79,
   "hidden": true
  },
  "object5": {
   "model": "sohon",
   "zone": "a",
   "at": [
    -12,
    0.48,
    -0.62
   ],
   "scale": 1.35,
   "hidden": true
  },
  "page5": {
   "model": "trangbay",
   "zone": "a",
   "at": [
    -12.38,
    1.48,
    -0.84
   ],
   "scale": 1.2,
   "hidden": true
  },
  "ship5": {
   "model": "tau",
   "zone": "c",
   "at": [
    11.3,
    1.51,
    -1.18
   ],
   "scale": 0.57,
   "hidden": true
  },
  "hour": {
   "model": "catgio",
   "zone": "c",
   "at": [
    12,
    0.61,
    -0.65
   ],
   "scale": 1.6,
   "hidden": true
  },
  "sample": {
   "model": "loikhuan",
   "zone": "c",
   "at": [
    12,
    0.69,
    -0.65
   ],
   "scale": 1.42,
   "hidden": true
  }
 },
 "sharedProps": [
  "comTrang",
  "trangbay",
  "tau",
  "ruot",
  "thanNguoi",
  "chatBo",
  "loikhuan",
  "mam",
  "sohon",
  "catgio"
 ],
 "dress": [],
 "scenes": [
  {
   "zone": "a",
   "title": "Cơm đi đâu rồi?",
   "light": "morning",
   "travelMs": 4810,
   "camera": {
    "target": [
     -12,
     0.91,
     -0.6
    ],
    "dist": 4.31,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "close": {
    "target": [
     -12,
     0.91,
     -0.6
    ],
    "dist": 4.31,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": -13.120000000000001,
     "z": -0.21,
     "yaw": 22
    },
    "lichnho": {
     "x": -10.879999999999999,
     "z": -0.32,
     "yaw": -22
    },
    "sao": {
     "x": -11.12,
     "y": 1.27,
     "z": -0.72,
     "yaw": -15
    },
    "deoem": {
     "x": -9.94,
     "z": -0.47,
     "yaw": -20.6
    },
    "minh": {
     "x": -14.07,
     "z": -0.64,
     "yaw": 20.7
    }
   },
   "setup": [
    [
     "show",
     "object1"
    ]
   ],
   "cham": [
    {
     "goc": "t1.c1",
     "at": "minh",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t1.c2",
     "at": "deoem",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t1.c3",
     "at": "sao",
     "d": [
      0,
      0.24,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t1.l1",
     "do": [
      [
       "pose",
       "com",
       "gasp",
       [
        -12,
        2
       ],
       true
      ],
      [
       "emit",
       "sparkle",
       [
        -12,
        0.74,
        -0.61
       ],
       {
        "n": 16,
        "area": [
         0.37,
         0.29,
         0.13
        ]
       }
      ],
      [
       "put",
       "page1",
       [
        -14.2,
        1.9,
        -1
       ],
       null,
       0,
       0
      ],
      [
       "put",
       "page1",
       [
        -12.27,
        1.45,
        -0.68
       ],
       null,
       1430,
       0.32
      ]
     ]
    },
    {
     "goc": "t1.l2",
     "do": [
      [
       "pose",
       "lichnho",
       "wave",
       [
        -12,
        2
       ],
       true
      ],
      [
       "turn",
       "object1",
       [
        0,
        -15,
        0
       ],
       880,
       [
        0,
        6,
        0
       ]
      ],
      [
       "hide",
       "page1"
      ]
     ],
     "focus": {
      "target": [
       -12,
       0.81,
       -0.58
      ],
      "dist": 3.31,
      "yaw": 4,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t1.l3",
     "do": [
      [
       "pose",
       "deoem",
       "gasp",
       [
        -12,
        2
       ],
       true
      ],
      [
       "turn",
       "object1",
       [
        0,
        0,
        0
       ],
       580,
       [
        0,
        -15,
        0
       ]
      ],
      [
       "glow",
       "object1",
       0.37,
       550,
       0
      ]
     ],
     "focus": {
      "target": [
       -10.887599999999999,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": 6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t1.l4",
     "do": [
      [
       "pose",
       "minh",
       "cheer",
       [
        -12,
        2
       ],
       true
      ],
      [
       "fly",
       "sao",
       [
        -12.72,
        1.31,
        -0.63
       ],
       [
        -12,
        2
       ],
       0.85
      ]
     ],
     "focus": {
      "target": [
       -13.1178,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": -6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t1.l5",
     "do": [
      [
       "pose",
       "com",
       "cheer",
       [
        -12,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       -12,
       0.81,
       -0.58
      ],
      "dist": 3.31,
      "yaw": 4,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t1.l6",
     "do": [
      [
       "pose",
       "deoem",
       "cheer",
       [
        -12,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       -10.887599999999999,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": 6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t1.l7",
     "do": [
      [
       "pose",
       "minh",
       "wave",
       [
        -12,
        2
       ],
       true
      ],
      [
       "put",
       "ship1",
       [
        -12.25,
        1.2,
        -0.74
       ],
       null,
       0,
       0
      ],
      [
       "put",
       "ship1",
       [
        -8.42,
        1.76,
        -1.04
       ],
       null,
       1950,
       0.68
      ]
     ],
     "focus": {
      "target": [
       -13.1178,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": -6,
      "pitch": 5,
      "fov": 41
     }
    }
   ]
  },
  {
   "zone": "b",
   "title": "Đường hầm rất dài",
   "light": "day",
   "travelMs": 4810,
   "camera": {
    "target": [
     0,
     0.91,
     -0.6
    ],
    "dist": 4.31,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "close": {
    "target": [
     0,
     0.91,
     -0.6
    ],
    "dist": 4.31,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": -1.12,
     "z": -0.21,
     "yaw": 22
    },
    "lichnho": {
     "x": 1.12,
     "z": -0.32,
     "yaw": -22
    },
    "sao": {
     "x": 0.88,
     "y": 1.27,
     "z": -0.72,
     "yaw": -15
    },
    "deoem": {
     "x": 2.06,
     "z": -0.47,
     "yaw": -20.6
    }
   },
   "setup": [
    [
     "hide",
     "object1"
    ],
    [
     "hide",
     "page1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "show",
     "object2"
    ],
    [
     "show",
     "ship2"
    ],
    [
     "show",
     "map"
    ],
    [
     "size",
     "object2",
     0.22023809523809523,
     0
    ],
    [
     "put",
     "object2",
     [
      0,
      0.6699999999999999,
      -0.68
     ],
     null,
     0,
     0
    ]
   ],
   "cham": [
    {
     "goc": "t2.c1",
     "at": "lichnho",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t2.c2",
     "at": "deoem",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t2.c3",
     "at": "com",
     "d": [
      0,
      0.5,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t2.l1",
     "do": [
      [
       "pose",
       "com",
       "wave",
       [
        0,
        2
       ],
       true
      ],
      [
       "emit",
       "sparkle",
       [
        0,
        0.74,
        -0.61
       ],
       {
        "n": 16,
        "area": [
         0.37,
         0.29,
         0.13
        ]
       }
      ],
      [
       "put",
       "ship2",
       [
        -1.52,
        1.49,
        -1.6
       ],
       null,
       0,
       0
      ],
      [
       "put",
       "ship2",
       [
        -0.38,
        1.62,
        -1.4
       ],
       null,
       1280,
       0.26
      ]
     ]
    },
    {
     "goc": "t2.l2",
     "do": [
      [
       "pose",
       "lichnho",
       "reachTouch",
       [
        0,
        2
       ],
       true
      ],
      [
       "turn",
       "object2",
       [
        0,
        -15,
        0
       ],
       880,
       [
        0,
        6,
        0
       ]
      ],
      [
       "hide",
       "map"
      ],
      [
       "put",
       "object2",
       [
        0,
        0.74,
        -0.61
       ],
       null,
       430,
       0
      ],
      [
       "size",
       "object2",
       1,
       520,
       0.22023809523809523
      ]
     ],
     "focus": {
      "target": [
       0,
       0.81,
       -0.58
      ],
      "dist": 3.31,
      "yaw": 4,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t2.l3",
     "do": [
      [
       "pose",
       "deoem",
       "gasp",
       [
        0,
        2
       ],
       true
      ],
      [
       "turn",
       "object2",
       [
        0,
        0,
        0
       ],
       580,
       [
        0,
        -15,
        0
       ]
      ],
      [
       "glow",
       "object2",
       0.37,
       550,
       0
      ]
     ],
     "focus": {
      "target": [
       1.1124,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": 6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t2.l4",
     "do": [
      [
       "pose",
       "lichnho",
       "idle",
       [
        0,
        2
       ],
       true
      ],
      [
       "fly",
       "sao",
       [
        -0.72,
        1.31,
        -0.63
       ],
       [
        0,
        2
       ],
       0.85
      ]
     ]
    },
    {
     "goc": "t2.l5",
     "do": [
      [
       "pose",
       "sao",
       "cheer",
       [
        0,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       0,
       0.81,
       -0.58
      ],
      "dist": 3.31,
      "yaw": 4,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t2.l6",
     "do": [
      [
       "pose",
       "lichnho",
       "wave",
       [
        0,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       0.5264,
       0.83,
       -0.56
      ],
      "dist": 3.81,
      "yaw": -4,
      "pitch": 5,
      "fov": 41
     }
    }
   ],
   "leave": [
    [
     "hide",
     "object1"
    ]
   ]
  },
  {
   "zone": "b",
   "title": "Lông nhung hút chất bổ",
   "light": "day",
   "travelMs": 4810,
   "camera": {
    "target": [
     0,
     0.91,
     -0.6
    ],
    "dist": 4.31,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "close": {
    "target": [
     0,
     0.91,
     -0.6
    ],
    "dist": 4.31,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": -1.12,
     "z": -0.21,
     "yaw": 22
    },
    "lichnho": {
     "x": 1.12,
     "z": -0.32,
     "yaw": -22
    },
    "sao": {
     "x": 0.88,
     "y": 1.27,
     "z": -0.72,
     "yaw": -15
    },
    "deoem": {
     "x": 2.06,
     "z": -0.47,
     "yaw": -20.6
    }
   },
   "setup": [
    [
     "hide",
     "object1"
    ],
    [
     "hide",
     "page1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "object2"
    ],
    [
     "hide",
     "ship2"
    ],
    [
     "hide",
     "map"
    ],
    [
     "show",
     "object3"
    ],
    [
     "show",
     "ship3"
    ],
    [
     "show",
     "side3"
    ],
    [
     "put",
     "side3",
     [
      -0.67,
      0.99,
      -0.29
     ],
     null,
     0,
     0
    ]
   ],
   "cham": [
    {
     "goc": "t3.c1",
     "at": "lichnho",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t3.c2",
     "at": "com",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t3.c3",
     "at": "deoem",
     "d": [
      0,
      0.5,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t3.l1",
     "do": [
      [
       "pose",
       "com",
       "cheer",
       [
        0,
        2
       ],
       true
      ],
      [
       "emit",
       "sparkle",
       [
        0,
        0.74,
        -0.61
       ],
       {
        "n": 16,
        "area": [
         0.37,
         0.29,
         0.13
        ]
       }
      ],
      [
       "put",
       "ship3",
       [
        -1.52,
        1.49,
        -1.6
       ],
       null,
       0,
       0
      ],
      [
       "put",
       "ship3",
       [
        -0.38,
        1.62,
        -1.4
       ],
       null,
       1280,
       0.26
      ]
     ]
    },
    {
     "goc": "t3.l2",
     "do": [
      [
       "pose",
       "lichnho",
       "pointAt",
       [
        0,
        2
       ],
       true
      ],
      [
       "turn",
       "object3",
       [
        0,
        -15,
        0
       ],
       880,
       [
        0,
        6,
        0
       ]
      ]
     ],
     "focus": {
      "target": [
       0,
       0.81,
       -0.58
      ],
      "dist": 3.31,
      "yaw": 4,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t3.l3",
     "do": [
      [
       "pose",
       "com",
       "cheer",
       [
        0,
        2
       ],
       true
      ],
      [
       "turn",
       "object3",
       [
        0,
        0,
        0
       ],
       580,
       [
        0,
        -15,
        0
       ]
      ],
      [
       "glow",
       "object3",
       0.37,
       550,
       0
      ]
     ],
     "focus": {
      "target": [
       -0.5264,
       0.83,
       -0.56
      ],
      "dist": 3.81,
      "yaw": -4,
      "pitch": 5,
      "fov": 41
     },
     "interactive": {
      "hint": "Chạm theo ba khúc quanh của ruột non.",
      "doneText": "Ruột non cuộn gọn trong bụng.",
      "focus": {
       "target": [
        0,
        0.78,
        -0.63
       ],
       "dist": 2.76,
       "yaw": 0,
       "pitch": 5,
       "fov": 41
      },
      "onDone": [
       [
        "glow",
        "object3",
        0.37,
        550,
        0
       ],
       [
        "emit",
        "sparkle",
        [
         0,
         0.74,
         -0.61
        ],
        {
         "n": 16,
         "area": [
          0.37,
          0.29,
          0.13
         ]
        }
       ],
       [
        "pose",
        "com",
        "cheer",
        [
         0,
         2
        ],
        true
       ]
      ],
      "type": "tap",
      "seq": true,
      "targets": [
       {
        "at": [
         -0.35279999999999995,
         1.1062400000000001,
         -0.34
        ],
        "size": 51,
        "times": 1,
        "each": [
         [
          "emit",
          "sparkle",
          [
           -0.35279999999999995,
           1.1062400000000001,
           -0.34
          ],
          {
           "n": 16,
           "area": [
            0.37,
            0.29,
            0.13
           ]
          }
         ],
         [
          "glow",
          "object3",
          0.37,
          550,
          0
         ]
        ]
       },
       {
        "at": [
         0.35447999999999996,
         0.78536,
         -0.34
        ],
        "size": 51,
        "times": 1,
        "each": [
         [
          "emit",
          "sparkle",
          [
           0.35447999999999996,
           0.78536,
           -0.34
          ],
          {
           "n": 16,
           "area": [
            0.37,
            0.29,
            0.13
           ]
          }
         ],
         [
          "glow",
          "object3",
          0.37,
          550,
          0
         ]
        ]
       },
       {
        "at": [
         -0.3024,
         0.4208,
         -0.34
        ],
        "size": 51,
        "times": 1,
        "each": [
         [
          "emit",
          "sparkle",
          [
           -0.3024,
           0.4208,
           -0.34
          ],
          {
           "n": 16,
           "area": [
            0.37,
            0.29,
            0.13
           ]
          }
         ],
         [
          "glow",
          "object3",
          0.37,
          550,
          0
         ]
        ]
       }
      ]
     }
    },
    {
     "goc": "t3.l4",
     "do": [
      [
       "pose",
       "deoem",
       "gasp",
       [
        0,
        2
       ],
       true
      ],
      [
       "fly",
       "sao",
       [
        -0.72,
        1.31,
        -0.63
       ],
       [
        0,
        2
       ],
       0.85
      ]
     ],
     "focus": {
      "target": [
       1.1124,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": 6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t3.l5",
     "do": [
      [
       "pose",
       "lichnho",
       "wave",
       [
        0,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       0,
       0.81,
       -0.58
      ],
      "dist": 3.31,
      "yaw": 4,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t3.l6",
     "do": [
      [
       "pose",
       "sao",
       "cheer",
       [
        0,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       0.41359999999999997,
       0.83,
       -0.56
      ],
      "dist": 3.81,
      "yaw": -4,
      "pitch": 5,
      "fov": 41
     }
    }
   ],
   "leave": [
    [
     "hide",
     "object2"
    ]
   ]
  },
  {
   "zone": "c",
   "title": "Gặp Bé Lợi Khuẩn",
   "light": "day",
   "travelMs": 4810,
   "camera": {
    "target": [
     12,
     0.91,
     -0.6
    ],
    "dist": 4.31,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "close": {
    "target": [
     12,
     0.91,
     -0.6
    ],
    "dist": 4.31,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": 10.879999999999999,
     "z": -0.21,
     "yaw": 22
    },
    "lichnho": {
     "x": 13.120000000000001,
     "z": -0.32,
     "yaw": -22
    },
    "sao": {
     "x": 12.88,
     "y": 1.27,
     "z": -0.72,
     "yaw": -15
    },
    "deoem": {
     "x": 14.06,
     "z": -0.47,
     "yaw": -20.6
    },
    "loikhuan": {
     "x": 9.93,
     "z": -0.64,
     "yaw": 20.7
    }
   },
   "setup": [
    [
     "hide",
     "object1"
    ],
    [
     "hide",
     "page1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "object2"
    ],
    [
     "hide",
     "ship2"
    ],
    [
     "hide",
     "map"
    ],
    [
     "hide",
     "object3"
    ],
    [
     "hide",
     "ship3"
    ],
    [
     "hide",
     "side3"
    ],
    [
     "show",
     "object4"
    ],
    [
     "show",
     "ship4"
    ]
   ],
   "cham": [
    {
     "goc": "t4.c1",
     "at": "loikhuan",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t4.c2",
     "at": "deoem",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t4.c3",
     "at": "lichnho",
     "d": [
      0,
      0.5,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t4.l1",
     "do": [
      [
       "pose",
       "com",
       "pointAt",
       [
        12,
        2
       ],
       true
      ],
      [
       "emit",
       "sparkle",
       [
        12,
        0.74,
        -0.61
       ],
       {
        "n": 16,
        "area": [
         0.37,
         0.29,
         0.13
        ]
       }
      ],
      [
       "put",
       "ship4",
       [
        10.48,
        1.49,
        -1.6
       ],
       null,
       0,
       0
      ],
      [
       "put",
       "ship4",
       [
        11.62,
        1.62,
        -1.4
       ],
       null,
       1280,
       0.26
      ]
     ]
    },
    {
     "goc": "t4.l2",
     "do": [
      [
       "pose",
       "loikhuan",
       "cheer",
       [
        12,
        2
       ],
       true
      ],
      [
       "turn",
       "object4",
       [
        0,
        -15,
        0
       ],
       880,
       [
        0,
        6,
        0
       ]
      ],
      [
       "show",
       "side4"
      ],
      [
       "glow",
       "side4",
       0.37,
       550,
       0
      ]
     ],
     "focus": {
      "target": [
       10.8822,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": -6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t4.l3",
     "do": [
      [
       "pose",
       "sao",
       "gasp",
       [
        12,
        2
       ],
       true
      ],
      [
       "turn",
       "object4",
       [
        0,
        0,
        0
       ],
       580,
       [
        0,
        -15,
        0
       ]
      ],
      [
       "glow",
       "object4",
       0.37,
       550,
       0
      ],
      [
       "put",
       "side4",
       [
        12.42,
        1.03,
        -0.22
       ],
       null,
       1100,
       0.24
      ]
     ],
     "focus": {
      "target": [
       12.4136,
       0.83,
       -0.56
      ],
      "dist": 3.81,
      "yaw": -4,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t4.l4",
     "do": [
      [
       "pose",
       "lichnho",
       "wave",
       [
        12,
        2
       ],
       true
      ],
      [
       "fly",
       "sao",
       [
        11.28,
        1.31,
        -0.63
       ],
       [
        12,
        2
       ],
       0.85
      ],
      [
       "put",
       "side4",
       [
        11.48,
        0.39,
        -0.35
       ],
       null,
       880,
       0.21
      ]
     ],
     "interactive": {
      "type": "pick",
      "hint": "Bé Lợi Khuẩn thích món nào?",
      "options": [
       "Rau xanh",
       "Kẹo cứng"
      ],
      "answer": 0,
      "doneText": "Rau xanh!",
      "onDone": [
       [
        "glow",
        "object4",
        0.37,
        550,
        0
       ],
       [
        "pose",
        "com",
        "cheer",
        [
         12,
         2
        ],
        true
       ]
      ]
     }
    },
    {
     "goc": "t4.l5",
     "do": [
      [
       "pose",
       "loikhuan",
       "cheer",
       [
        12,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       10.8822,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": -6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t4.l6",
     "do": [
      [
       "pose",
       "deoem",
       "gasp",
       [
        12,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       13.112400000000001,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": 6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t4.l7",
     "do": [
      [
       "pose",
       "loikhuan",
       "cheer",
       [
        12,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       10.8822,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": -6,
      "pitch": 5,
      "fov": 41
     }
    }
   ],
   "leave": [
    [
     "hide",
     "object3"
    ],
    [
     "hide",
     "side3"
    ]
   ]
  },
  {
   "zone": "c",
   "title": "Bạn mới lên tàu",
   "light": "golden",
   "travelMs": 4900,
   "camera": {
    "target": [
     12,
     0.89,
     -0.64
    ],
    "dist": 4.32,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "close": {
    "target": [
     12,
     0.89,
     -0.64
    ],
    "dist": 4.32,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": 10.879999999999999,
     "z": -0.21,
     "yaw": 22
    },
    "lichnho": {
     "x": 13.120000000000001,
     "z": -0.32,
     "yaw": -22
    },
    "sao": {
     "x": 12.88,
     "y": 1.27,
     "z": -0.72,
     "yaw": -15
    },
    "deoem": {
     "x": 14.06,
     "z": -0.47,
     "yaw": -20.6
    },
    "loikhuan": {
     "x": 9.93,
     "z": -0.64,
     "yaw": 20.7
    }
   },
   "setup": [
    [
     "hide",
     "object1"
    ],
    [
     "hide",
     "page1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "object2"
    ],
    [
     "hide",
     "ship2"
    ],
    [
     "hide",
     "map"
    ],
    [
     "hide",
     "object3"
    ],
    [
     "hide",
     "ship3"
    ],
    [
     "hide",
     "side3"
    ],
    [
     "hide",
     "object4"
    ],
    [
     "hide",
     "ship4"
    ],
    [
     "hide",
     "side4"
    ],
    [
     "show",
     "ship5"
    ],
    [
     "show",
     "sample"
    ]
   ],
   "cham": [
    {
     "goc": "t5.c1",
     "at": "loikhuan",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t5.c2",
     "at": "com",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t5.c3",
     "at": "deoem",
     "d": [
      0,
      0.5,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t5.l1",
     "do": [
      [
       "pose",
       "com",
       "gasp",
       [
        12,
        2
       ],
       true
      ],
      [
       "glow",
       "sample",
       0.37,
       550,
       0
      ],
      [
       "put",
       "ship5",
       [
        11.5,
        1.57,
        -1.14
       ],
       null,
       0,
       0
      ]
     ],
     "focus": {
      "target": [
       12,
       0.94,
       -0.64
      ],
      "dist": 4.35,
      "yaw": 0,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t5.l2",
     "do": [
      [
       "pose",
       "com",
       "pointAt",
       [
        12,
        2
       ],
       true
      ],
      [
       "glow",
       "sample",
       0.37,
       550,
       0
      ]
     ],
     "focus": {
      "target": [
       12,
       0.94,
       -0.64
      ],
      "dist": 4.35,
      "yaw": 0,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t5.l3",
     "do": [
      [
       "pose",
       "com",
       "pointAt",
       [
        12,
        2
       ],
       true
      ],
      [
       "glow",
       "sample",
       0.37,
       550,
       0
      ],
      [
       "hide",
       "sample"
      ],
      [
       "show",
       "hour"
      ],
      [
       "turn",
       "hour",
       [
        0,
        0,
        180
       ],
       590
      ],
      [
       "call",
       "exit",
       2
      ]
     ],
     "focus": {
      "target": [
       12,
       0.94,
       -0.64
      ],
      "dist": 4.35,
      "yaw": 0,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t5.l4",
     "do": [
      [
       "appear",
       "com",
       [
        -13.120000000000001,
        0,
        -0.21
       ],
       [
        -12,
        3
       ]
      ],
      [
       "appear",
       "lichnho",
       [
        -10.879999999999999,
        0,
        -0.32
       ],
       [
        -12,
        3
       ]
      ],
      [
       "appear",
       "sao",
       [
        -11.12,
        1.27,
        -0.72
       ],
       [
        -12,
        3
       ]
      ],
      [
       "appear",
       "deoem",
       [
        -9.94,
        0,
        -0.47
       ],
       [
        -12,
        3
       ]
      ],
      [
       "appear",
       "minh",
       [
        -14.07,
        0,
        -0.64
       ],
       [
        -12,
        3
       ]
      ],
      [
       "appear",
       "loikhuan",
       [
        -9.03,
        0,
        -0.47
       ],
       [
        -12,
        3
       ]
      ],
      [
       "hide",
       "hour"
      ],
      [
       "hide",
       "ship5"
      ],
      [
       "show",
       "object5"
      ],
      [
       "light",
       "golden",
       550
      ],
      [
       "emit",
       "sparkle",
       [
        -12,
        0.92,
        -0.67
       ],
       {
        "n": 16,
        "area": [
         0.37,
         0.29,
         0.13
        ]
       }
      ],
      [
       "pose",
       "lichnho",
       "cheer",
       [
        -12,
        2
       ],
       true
      ],
      [
       "fly",
       "sao",
       [
        -12.72,
        1.31,
        -0.63
       ],
       [
        -12,
        2
       ],
       0.85
      ]
     ],
     "focus": {
      "target": [
       -12,
       0.94,
       -0.64
      ],
      "dist": 4.45,
      "yaw": 0,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t5.l5",
     "do": [
      [
       "pose",
       "deoem",
       "gasp",
       [
        -12,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       -12,
       0.94,
       -0.64
      ],
      "dist": 4.45,
      "yaw": 0,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t5.l6",
     "do": [
      [
       "pose",
       "com",
       "cheer",
       [
        -12,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       -12,
       0.94,
       -0.64
      ],
      "dist": 4.45,
      "yaw": 0,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t5.l7",
     "do": [
      [
       "pose",
       "com",
       "holdShow",
       [
        -12,
        2
       ],
       true
      ],
      [
       "put",
       "page5",
       [
        -12,
        0.95,
        -0.61
       ],
       null,
       0,
       0
      ],
      [
       "put",
       "page5",
       [
        -9.4,
        1.96,
        -1.18
       ],
       null,
       2160,
       0.43
      ]
     ],
     "focus": {
      "target": [
       -12,
       0.94,
       -0.64
      ],
      "dist": 4.45,
      "yaw": 0,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "text": "Mấy câu hỏi nhỏ nào!",
     "do": [],
     "interactive": {
      "type": "quiz"
     },
     "focus": {
      "target": [
       -12,
       0.94,
       -0.64
      ],
      "dist": 4.45,
      "yaw": 0,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "ket",
     "do": [
      [
       "pose",
       "com",
       "cheer",
       [
        -12,
        2
       ],
       true
      ],
      [
       "pose",
       "lichnho",
       "wave",
       [
        -12,
        2
       ],
       true
      ],
      [
       "emit",
       "confetti",
       [
        -12,
        1.66,
        -0.74
       ],
       {
        "n": 27
       }
      ]
     ],
     "focus": {
      "target": [
       -12,
       0.94,
       -0.64
      ],
      "dist": 4.45,
      "yaw": 0,
      "pitch": 5,
      "fov": 41
     }
    }
   ],
   "leave": [
    [
     "hide",
     "object4"
    ],
    [
     "hide",
     "side4"
    ]
   ]
  }
 ]
}

CHAPTER_SCRIPT.calls={exit({world,now,run},beat){
 if(now)return
 const ms=4950
 run(['put','ship5',[-12,.49,-.8],null,ms,.58])
 world.camera.relight('golden@a',ms)
 world.tween(ms,t=>{
  if(window.__story.getSceneIdx()!==4||window.__story.getBeatIdx()!==beat)return
  const p=world.props.ship5.getPosition()
  world.camera.focus({target:[p.x,1.03+Math.sin(t*Math.PI)*.48,-.7],yaw:0,pitch:5,dist:4.45+1.42*Math.sin(t*Math.PI),fov:41},true)
 })
}}
