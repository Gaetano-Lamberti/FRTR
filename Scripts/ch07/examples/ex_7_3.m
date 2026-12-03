% Example 7.3 - steady states of an adiabatic CSTR
R = 8.314;  Ea = 70e3;  k300 = 0.010;
dTad = 75;  tau = 10;                    % K, min
k = @(T) k300*exp(-Ea/R*(1./T - 1/300));
G = @(T) dTad*k(T)*tau./(1 + k(T)*tau);  % heat generation, (7.6)
for T0 = [280 290 300]
    Ts = steady_states(G, T0, dTad);
    fprintf('T0 = %d K:%s\n', T0, sprintf(' %.1f K (X = %.3f)', ...
            [Ts; (Ts - T0)/dTad]))
end
T0g = 270:0.1:330;
n = arrayfun(@(T0) numel(steady_states(G, T0, dTad)), T0g);
fprintf('three steady states for T0 = %.0f-%.0f K\n', ...
        min(T0g(n == 3)), max(T0g(n == 3)))

function Ts = steady_states(G, T0, dTad)
F  = @(T) G(T) - (T - T0);               % generation - removal
Tg = linspace(T0, T0 + dTad + 1, 4001);
i  = find(diff(sign(F(Tg))));            % sign changes
Ts = arrayfun(@(j) fzero(F, Tg([j j+1])), i);
end
